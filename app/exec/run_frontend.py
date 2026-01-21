from app.exec._utils import resolve_path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from granian import Granian
from granian.constants import Interfaces


def create_app() -> FastAPI:
    app = FastAPI()
    static_dir = resolve_path("static")
    if not (static_dir / "index.html").exists():
        raise FileNotFoundError(f"Index file not found in {static_dir / 'index.html'}")

    app.mount("/", StaticFiles(directory=static_dir, html=True), name="static")
    return app


app = create_app()


def run_frontend(host: str, port: int, stop_event=None) -> None:
    try:
        target = "app.exec.run_frontend:app"
        server = Granian(
            target=target,
            address=host,
            port=port,
            interface=Interfaces.ASGI,
        )
        server.serve()
    except Exception as e:
        if stop_event is not None:
            stop_event.set()
        print(f"Error running frontend: {e}")
        raise


if __name__ == "__main__":
    run_frontend("127.0.0.1", 3000)
