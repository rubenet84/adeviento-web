import reflex as rx
from adeviento_web.styles.styles import Color, Size
from adeviento_web.components.header_text import header_text
import adeviento_web.styles.styles as styles

def partners() -> rx.Component:
    return rx.vstack(
        rx.vstack(
            header_text(
                "star",
                "Patrocinado por",
                dark=False
                ),
                rx.text("Con el apoyo de la comunidad y los patrocinadores costearé los 24 regalos. Imagínate tu logo aqui y en todas las comunicaciones diarias durante el evento."),
                rx.el.span("¿Quieres apoyar esta iniciativa? Escríbeme a braismoure@mouredev.com"),
                padding_y=Size.BIG.value,
                style=styles.max_width_style
            ),
        background=Color.ACCENT.value,
        width="100%",
        align="center"
    )