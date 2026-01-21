import subprocess
import sys
from pathlib import Path

from app.exec._utils import cleanup_process, get_granian_path
from reflex.istate.manager import reset_disk_state_manager
from reflex.reflex import _skip_compile
from reflex.utils.prerequisites import get_and_validate_app


def run_backend(target: str, host: str, port: int, log_level: str):
    cwd = Path.cwd()
    if str(cwd) not in sys.path:
        sys.path.insert(0, str(cwd))

    try:
        _skip_compile()
        reset_disk_state_manager()
        get_and_validate_app()

        granian_path = get_granian_path()

        process = subprocess.Popen(  # noqa: S603
            [
                granian_path,
                "--host",
                host,
                "--port",
                str(port),
                "--log-level",
                log_level,
                "--interface",
                "asgi",
                "--factory",
                target,
            ],
        )
    except Exception as e:
        print(f"Error running backend: {e}")
        raise

    def cleanup():
        cleanup_process(process)

    return cleanup


if __name__ == "__main__":
    import time

    cleanup = run_backend("app.main:app", "127.0.0.1", 8000, "debug")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        cleanup()
        sys.exit(0)
