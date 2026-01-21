# ruff: noqa: E402
import reflex.config as config
import reflex.utils.exec as reflex_exec
import reflex.utils.prerequisites as prerequisites

ori_get_config = config.get_config


def get_config(reload: bool = False):
    reload = False
    return ori_get_config(reload)


def check_app_name(config: config.Config):
    config._app_name_is_valid = True


def get_app_file():
    return config.get_config().module


# Import rxconfig to ensure it is loaded
import rxconfig

# Override prerequisites.assert_in_reflex_dir to avoid RuntimeError `rxconfig.py` not found
prerequisites.assert_in_reflex_dir = lambda: None
# Override prerequisites._check_app_name to avoid module not found error
prerequisites._check_app_name = check_app_name
# Override config.get_config to avoid reload config
config.get_config = get_config
# Override reflex_exec.get_app_file to avoid module not found error
reflex_exec.get_app_file = get_app_file


import os
import sys
from importlib import reload
from multiprocessing import Event, Process, freeze_support, set_executable

from dotenv import load_dotenv

from app.exec._utils import resolve_path
from app.exec.run_backend import run_backend
from app.exec.run_frontend import run_frontend
from app.exec.run_pywebview import run_pywebview


def run():
    # Freeze support for multiprocessing
    freeze_support()
    if getattr(sys, "frozen", False):
        set_executable(sys.executable)

    # Load environment variables
    DOTENV_PATH = resolve_path(".env.prod")
    success = load_dotenv(DOTENV_PATH)
    if not success:
        raise ValueError("Failed to load .env.prod")

    # Reload rxconfig to ensure environment variables are loaded
    reload(rxconfig)
    reflex_config = get_config()

    # Get config values
    frontend_port = reflex_config.frontend_port
    if frontend_port is None:
        raise ValueError("Frontend port is not set")

    app_module_import = reflex_config.app_module_import
    if app_module_import is None:
        raise ValueError("App module import is not set")

    backend_port = reflex_config.backend_port
    if backend_port is None:
        raise ValueError("Backend port is not set")

    loglevel = reflex_config.loglevel.value
    if loglevel is None:
        raise ValueError("Log level is not set")
    if loglevel == "default":
        loglevel = "info"

    debug = os.environ.get("PYWEBVIEW_DEBUG", "false").lower() == "true"

    # Create event for stopping the application
    stop_event = Event()

    frontend_process = Process(
        target=run_frontend,
        args=("127.0.0.1", frontend_port, stop_event),
    )
    pywebview_process = Process(
        target=run_pywebview,
        args=("127.0.0.1", frontend_port, debug, stop_event),
    )

    backend_cleanup = run_backend(
        app_module_import,
        "127.0.0.1",
        backend_port,
        loglevel,
    )

    frontend_process.start()
    pywebview_process.start()

    try:
        stop_event.wait()
    except KeyboardInterrupt:
        print("Keyboard interrupted")
    finally:
        backend_cleanup()
        if pywebview_process.is_alive():
            pywebview_process.terminate()
        if frontend_process.is_alive():
            frontend_process.terminate()
        pywebview_process.join(timeout=5)
        frontend_process.join(timeout=5)

    print("Exiting...")
    sys.exit(0)


if __name__ == "__main__":
    try:
        run()
    except Exception as e:
        input(f"Error: {e}\nPress Enter to exit...\n")
        sys.exit(1)
