import shutil
import subprocess
import sys
from pathlib import Path

import reflex.config as config
from reflex.istate.manager import reset_disk_state_manager
from reflex.reflex import _skip_compile
from reflex.utils.prerequisites import get_and_validate_app


def get_granian_path():
    granian_path = "granian"
    if getattr(sys, "frozen", False):
        PYINSTALLER_DIR = getattr(sys, "_MEIPASS", None)
        if PYINSTALLER_DIR is not None:
            granian_path = shutil.which("granian", path=PYINSTALLER_DIR)
            if granian_path is None:
                raise FileNotFoundError("granian not found")
    return granian_path


def run_backend(config: config.Config):
    cwd = Path.cwd()
    if str(cwd) not in sys.path:
        sys.path.insert(0, str(cwd))

    _skip_compile()
    reset_disk_state_manager()
    get_and_validate_app()

    granian_path = get_granian_path()

    target = config.app_module_import
    host = config.backend_host
    port = config.backend_port
    log_level = config.loglevel.value
    log_level = "info" if log_level == "default" else log_level

    if target is None:
        raise ValueError("target must not be None")
    if host is None:
        raise ValueError("host must not be None")
    if port is None:
        raise ValueError("port must not be None")
    if log_level is None:
        raise ValueError("log_level must not be None")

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
    return process  # noqa: RET504
