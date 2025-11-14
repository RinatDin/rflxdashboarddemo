import reflex as rx

config = rx.Config(
    app_name="Startegem",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)