from typing import Any, TypedDict

import webview

WINDOW_TITLE = "My App"
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600


class PywebviewApiResult(TypedDict, total=False):
    success: bool
    result: Any | None
    error: str | None


class Api:
    def __init__(self):
        self.window: webview.Window | None = None

    def callWindowMethod(self, method: str, params: dict[str, Any] | None = None) -> PywebviewApiResult:
        if self.window is None:
            raise RuntimeError("Window is not created")
        try:
            method_func = getattr(self.window, method)
        except AttributeError:
            return PywebviewApiResult(
                success=False,
                result=None,
                error=f"Method {method} not found in PyWebView window",
            )

        try:
            result = method_func(**(params or {}))
        except Exception as e:
            return PywebviewApiResult(
                success=False,
                result=None,
                error=str(e),
            )
        else:
            return PywebviewApiResult(
                success=True,
                result=result,
                error=None,
            )

    def getWindowAttribute(self, name: str) -> PywebviewApiResult:
        if self.window is None:
            raise RuntimeError("Window is not created")
        try:
            attribute = getattr(self.window, name)
        except AttributeError:
            return PywebviewApiResult(
                success=False,
                result=None,
                error=f"Attribute {name} not found in PyWebView window",
            )
        else:
            return PywebviewApiResult(
                success=True,
                result=attribute,
                error=None,
            )

    def setWindowAttribute(self, name: str, value: Any) -> PywebviewApiResult:
        if self.window is None:
            raise RuntimeError("Window is not created")
        try:
            setattr(self.window, name, value)
        except Exception as e:
            return PywebviewApiResult(
                success=False,
                result=None,
                error=str(e),
            )
        else:
            return PywebviewApiResult(
                success=True,
                result=None,
                error=None,
            )


def run_pywebview(host: str, port: int, debug: bool = False, stop_event=None):
    def on_closed():
        if stop_event is not None:
            stop_event.set()

    try:
        js_api = Api()
        window = webview.create_window(
            WINDOW_TITLE,
            f"http://{host}:{port}",
            width=WINDOW_WIDTH,
            height=WINDOW_HEIGHT,
            js_api=js_api,
        )
        if window is not None:
            window.events.closed += on_closed
            js_api.window = window
        else:
            raise ValueError("Failed to create window")  # noqa: TRY301
        webview.start(debug=debug)
    except Exception as e:
        print(f"Error running pywebview window: {e}")
        if stop_event is not None:
            stop_event.set()
        raise


if __name__ == "__main__":
    run_pywebview("127.0.0.1", 3001, debug=True)
