"""PyBiz25 Home Page built with Reflex."""

import reflex as rx


# -----------------------------
# UI Subcomponents
# -----------------------------

def navbar() -> rx.Component:
    return rx.hstack(
        rx.hstack(
            rx.text("📊"),
            rx.text("PyBiz25", weight="bold", size="5"),
            spacing="3",
            align="center",
        ),
        rx.spacer(),
        rx.hstack(
            rx.link("Inicio", href="/"),
            rx.link("Documentación", href="https://github.com/Ibarjl/pybiz25", is_external=True),
            rx.link("Contacto", href="mailto:team@example.com"),
            spacing="6",
            align="center",
        ),
        rx.color_mode.button(variant="soft"),
        padding_y="12px",
        width="100%",
    )


def hero() -> rx.Component:
    return rx.section(
        rx.vstack(
            rx.heading("Impulsa tus datos con PyBiz25", size="9", align="center"),
            rx.text(
                "Pipeline ETL con Polars y un frontend ligero con Reflex para explorar tus datos.",
                size="5",
                color_scheme="gray",
                align="center",
                max_width="900px",
            ),
            rx.hstack(
                rx.link(rx.button("Empezar", size="3", color_scheme="blue"), href="/"),
                rx.link(
                    rx.button("Ver repo", size="3", variant="soft"),
                    href="https://github.com/Ibarjl/pybiz25",
                    is_external=True,
                ),
                spacing="3",
                align="center",
                justify="center",
            ),
            spacing="6",
            align="center",
            justify="center",
            min_height="60vh",
        ),
        padding_y="40px",
        width="100%",
    )


def feature_card(title: str, desc: str, icon: str) -> rx.Component:
    return rx.card(
        rx.vstack(
            rx.heading(icon + " " + title, size="5"),
            rx.text(desc, color_scheme="gray"),
            spacing="3",
            align="start",
        ),
        size="3",
        width="100%",
    )


def features() -> rx.Component:
    return rx.section(
        rx.vstack(
            rx.heading("¿Por qué PyBiz25?", size="7"),
            rx.text("Tecnologías modernas para ETL y visualización.", color_scheme="gray"),
            rx.vstack(
                feature_card(
                    "ETL ultrarrápido",
                    "Polars permite transformaciones y agregaciones muy eficientes.",
                    "⚡",
                ),
                feature_card(
                    "Frontend en Python",
                    "Reflex habilita construir interfaces declarativas sin salir de Python.",
                    "🐍",
                ),
                feature_card(
                    "Base escalable",
                    "Estructura preparada para añadir páginas y componentes fácilmente.",
                    "🏗️",
                ),
                spacing="4",
                width="100%",
            ),
            spacing="6",
            align="start",
            width="100%",
        ),
        padding_y="30px",
        width="100%",
    )


def footer() -> rx.Component:
    return rx.hstack(
        rx.text("© ", rx.code("PyBiz25"), " • ", rx.text("2025", as_child=True)),
        rx.spacer(),
        rx.link("GitHub", href="https://github.com/Ibarjl/pybiz25", is_external=True),
        padding_y="16px",
        width="100%",
        border_top="1px solid",
        border_color=rx.color("gray", 4),
    )


# -----------------------------
# Page
# -----------------------------

def index() -> rx.Component:
    return rx.container(
        navbar(),
        hero(),
        features(),
        footer(),
        size="3",
        padding_y="12px",
        max_width="1200px",
    )


# -----------------------------
# App
# -----------------------------
app = rx.App()
app.add_page(index, route="/", title="PyBiz25 • Inicio")
