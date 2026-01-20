import os
import sys
from http.server import HTTPServer, SimpleHTTPRequestHandler
from multiprocessing import Event, Process, freeze_support, set_executable
from pathlib import Path
from typing import cast

import reflex.config as config
import reflex.utils.exec as reflex_exec
import reflex.utils.prerequisites as prerequisites
import webview
from dotenv import load_dotenv
from reflex import constants
from reflex.reflex import _run

PYINSTALLER_DIR: str | None = getattr(sys, "_MEIPASS", None)
WINDOW_TITLE = "My App"
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

ori_get_config = config.get_config


def get_config(reload: bool = False):
    reload = False
    return ori_get_config(reload)


def check_app_name(config: config.Config):
    config._app_name_is_valid = True


def get_app_file():
    return config.get_config().module


# Import rxconfig to ensure it is loaded
import rxconfig  # noqa: E402, F401

# Override prerequisites.assert_in_reflex_dir to avoid RuntimeError `rxconfig.py` not found
prerequisites.assert_in_reflex_dir = lambda: None
# Override prerequisites._check_app_name to avoid module not found error
prerequisites._check_app_name = check_app_name

# Override config.get_config to avoid reload config
config.get_config = get_config

# Override reflex_exec.get_app_file to avoid module not found error
reflex_exec.get_app_file = get_app_file

# Import app to ensure pyinstaller package the app correctly.
import app  # noqa: E402, F401


def resolve_path(relative_path: str, base: Path | str = ".") -> Path:
    if PYINSTALLER_DIR:
        return Path(PYINSTALLER_DIR) / relative_path
    return Path(base) / relative_path


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        directory = resolve_path("static")
        if not (directory / "index.html").exists():
            raise FileNotFoundError(f"Index file not found in {directory / 'index.html'}")
        super().__init__(*args, directory=directory, **kwargs)


def run_frontend(stop_event):
    try:
        FRONTEND_PORT = int(cast("str", os.environ.get("REFLEX_FRONTEND_PORT")))
        server = HTTPServer(("localhost", FRONTEND_PORT), Handler)
        server.serve_forever()
    except Exception as e:
        print(f"Error running frontend: {e}")
        stop_event.set()


def run_backend(stop_event):
    try:
        ENV_MODE = cast("str", os.environ.get("REFLEX_ENV_MODE"))
        # reflex doesn't use 'REFLEX_ENV_MODE' environment variable.
        _run(
            env=constants.Env(ENV_MODE.lower()),
            frontend=False,
            backend=True,
        )
    except Exception as e:
        print(f"Error running reflex backend: {e}")
        stop_event.set()
        raise


def run_pywebview(stop_event):
    def on_closed():
        stop_event.set()

    try:
        FRONTEND_PORT = int(cast("str", os.environ.get("REFLEX_FRONTEND_PORT")))
        PYWEBVIEW_DEBUG = cast("str", os.environ.get("PYWEBVIEW_DEBUG")).lower() == "true"

        window = webview.create_window(
            WINDOW_TITLE,
            f"http://localhost:{FRONTEND_PORT}",
            width=WINDOW_WIDTH,
            height=WINDOW_HEIGHT,
        )
        if window is not None:
            window.events.closed += on_closed
        else:
            raise ValueError("Failed to create window")  # noqa: TRY301

        webview.start(debug=PYWEBVIEW_DEBUG)

    except Exception as e:
        print(f"Error running pywebview window: {e}")
        stop_event.set()


def run():
    freeze_support()
    if getattr(sys, "frozen", False):
        set_executable(sys.executable)
    stop_event = Event()
    frontend_process = Process(target=run_frontend, args=(stop_event,))
    backend_process = Process(target=run_backend, args=(stop_event,))
    pywebview_process = Process(target=run_pywebview, args=(stop_event,))

    backend_process.start()
    frontend_process.start()
    pywebview_process.start()

    try:
        stop_event.wait()
    except KeyboardInterrupt:
        print("Keyboard interrupted")

    if backend_process.is_alive():
        backend_process.terminate()
        backend_process.join()
    if frontend_process.is_alive():
        frontend_process.terminate()
        frontend_process.join()
    if pywebview_process.is_alive():
        pywebview_process.terminate()
        pywebview_process.join()

    print("Exiting...")
    sys.exit(0)


if __name__ == "__main__":
    try:
        DOTENV_PATH = resolve_path(".env.prod")
        success = load_dotenv(DOTENV_PATH)
        if not success:
            raise ValueError("Failed to load .env.prod")  # noqa: TRY301
        run()
    except Exception as e:
        input(f"Error: {e}\nPress Enter to exit...\n")
        sys.exit(1)
