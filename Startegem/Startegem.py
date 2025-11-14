"""Main Reflex entry point with sidebar layout."""

import reflex as rx

from rxconfig import config
from .sidebar import sidebar
from .pages import dashboard as dashboard_page
from .pages import analytics as analytics_page
from .pages import messages as messages_page
from .pages import projects as projects_page


class State(rx.State):
    """The app state."""


def index() -> rx.Component:
    """Landing page that renders alongside the sidebar."""
    return rx.hstack(
        sidebar(),
        rx.container(
            rx.color_mode.button(position="fixed", top="1rem", right="1rem"),
            rx.vstack(
                rx.heading("Welcome to Reflex!", size="9"),
                rx.text(
                    "Get started by editing ",
                    rx.code(f"{config.app_name}/{config.app_name}.py"),
                    size="5",
                ),
                rx.link(
                    rx.button(
                        "Кнопка",
                        border_radius="1em",
                        box_shadow="rgba(151, 65, 252, 0.8) 0 15px 30px -10px",
                        background_image="linear-gradient(144deg,#AF40FF,#5B42F3 50%,#00DDEB)",
                        box_sizing="border-box",
                        color="white",
                        opacity=1,
                    ),
                    href="https://reflex.dev/docs/getting-started/introduction/",
                    is_external=True,
                ),
                spacing="5",
                justify="center",
                min_height="85vh",
                width="100%",
            ),
            width="100%",
            padding="2rem",
        ),
        width="100%",
        align="start",
        spacing="0",
    )


app = rx.App()
app.add_page(index)


app.add_page(dashboard_page.dashboard, route="/dashboard")
app.add_page(analytics_page.analytics, route="/analytics")
app.add_page(messages_page.messages, route ="/messages")
app.add_page(projects_page.projects, route ="/projects")
