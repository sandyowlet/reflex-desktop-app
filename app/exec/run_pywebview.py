import webview

WINDOW_TITLE = "My App"
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600


def run_pywebview(host: str, port: int, debug: bool = False, stop_event=None):
    def on_closed():
        if stop_event is not None:
            stop_event.set()

    try:
        window = webview.create_window(
            WINDOW_TITLE,
            f"http://{host}:{port}",
            width=WINDOW_WIDTH,
            height=WINDOW_HEIGHT,
        )
        if window is not None:
            window.events.closed += on_closed
        else:
            raise ValueError("Failed to create window")  # noqa: TRY301
        webview.start(debug=debug)
    except Exception as e:
        print(f"Error running pywebview window: {e}")
        if stop_event is not None:
            stop_event.set()
        raise


if __name__ == "__main__":
    run_pywebview("127.0.0.1", 3000, debug=True)
