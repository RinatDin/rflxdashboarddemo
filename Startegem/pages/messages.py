import reflex as rx
from Startegem.sidebar import sidebar

def messages() -> rx.Component:
    return rx.hstack(
        sidebar(),
        rx.container(
            rx.heading("Сообщения", size="8"),
            rx.text("Здесь будет содержание новой страницы."),
            padding="2rem",
            width="100%",
        ),
        width="100%",
    )