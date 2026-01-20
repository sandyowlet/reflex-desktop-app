import reflex as rx

config = rx.Config(
    app_name="my_app",
    app_module_import="app.main",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ],
)
