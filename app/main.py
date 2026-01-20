"""Welcome to Reflex! This file outlines the steps to create a basic app."""

import reflex as rx
from rxconfig import config


class State(rx.State):
    """The app state."""

    count: int = 0

    @rx.event
    def increment(self) -> None:
        self.count += 1 if self.count < 10 else 0

    @rx.event
    def decrement(self) -> None:
        self.count -= 1 if self.count > 0 else 0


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
