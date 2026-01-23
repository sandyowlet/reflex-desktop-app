"""Welcome to Reflex! This file outlines the steps to create a basic app."""

from typing import Any

import reflex as rx
from rxconfig import config

open_file_dialog_script = """
function openFileDialog() {
    if (!window.pywebview || !window.pywebview.api) {
        console.error("Pywebview is not initialized");
        return {
            "success": False,
            "error": "Pywebview is not initialized",
        };
    }
    return window.pywebview.api.callWindowMethod("create_file_dialog");
}
"""


class State(rx.State):
    """The app state."""

    count: int = 0
    file_path: str = ""

    @rx.event
    def increment(self) -> None:
        self.count += 1 if self.count < 10 else 0

    @rx.event
    def decrement(self) -> None:
        self.count -= 1 if self.count > 0 else 0

    @rx.event
    def handle_file_dialog_result(self, result: dict[str, Any]):
        if result["success"]:
            file_paths = result["result"]
            if file_paths is not None and len(file_paths) > 0:
                self.file_path = file_paths[0]
            else:
                yield rx.toast("No file selected")
        else:
            yield rx.toast(result["error"])


def index() -> rx.Component:
    # Welcome Page (Index)
    return rx.container(
        rx.color_mode.button(position="top-right"),
        rx.vstack(
            rx.heading("Welcome to Reflex!", size="9"),
            rx.text(
                "Get started by editing ",
                rx.code(f"{config.app_name}/{config.app_module_import}.py"),
                size="5",
            ),
            rx.hstack(
                rx.button(
                    rx.icon("plus"),
                    on_click=State.increment,
                    class_name="px-1 py-1 rounded-xl",
                ),
                rx.text(f"Count: {State.count}"),
                rx.button(
                    rx.icon("minus"),
                    on_click=State.decrement,
                    class_name="px-1 py-1 rounded-xl",
                ),
                align="center",
            ),
            rx.hstack(
                rx.script(open_file_dialog_script),
                rx.button(
                    "Open Pywebview FileDialog",
                    class_name="px-1 py-1 rounded-xl",
                    on_click=rx.call_script(
                        "openFileDialog();",
                        callback=State.handle_file_dialog_result,
                    ),
                ),
                rx.text(f"File Path: {State.file_path}"),
                align="center",
            ),
            rx.link(
                rx.button("Check out our docs!"),
                href="https://reflex.dev/docs/getting-started/introduction/",
                is_external=True,
            ),
            spacing="5",
            justify="center",
            min_height="85vh",
        ),
    )


app = rx.App()
app.add_page(index)
