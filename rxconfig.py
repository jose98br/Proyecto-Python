import reflex as rx

config = rx.Config(
    app_name="pybiz25",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ],
)