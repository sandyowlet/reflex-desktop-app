import shutil
import subprocess
import sys
from pathlib import Path

PYINSTALLER_DIR: str | None = getattr(sys, "_MEIPASS", None)
IS_FROZEN: bool = getattr(sys, "frozen", False)


def get_granian_path() -> str:
    granian_path = "granian"
    if IS_FROZEN:
        if PYINSTALLER_DIR is not None:
            granian_path = shutil.which("granian", path=PYINSTALLER_DIR)
            if granian_path is None:
                raise FileNotFoundError("granian not found")
    return granian_path


def resolve_path(relative_path: str, base: Path | str = ".") -> Path:
    if PYINSTALLER_DIR:
        return Path(PYINSTALLER_DIR) / relative_path
    return Path(base) / relative_path


def cleanup_process(process: subprocess.Popen, timeout: int = 5) -> None:
    if process.poll() is None:
        process.terminate()
        try:
            process.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()
