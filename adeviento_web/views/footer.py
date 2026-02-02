import reflex as rx
from adeviento_web.styles.styles import Size,TextColor
import adeviento_web.constants as constants
import adeviento_web.styles.styles as styles

def footer() -> rx.Component:
    return rx.hstack(
        rx.vstack(
            rx.text("Calendario de aDEViento 2023", margin_top=Size.BIG.value),
            rx.link(
                    "Creado con ",
                    rx.el.i(class_name="nes-icon is-small heart"),
                    " (y gracias a ti) por MoureDev by Brais Moure",
                    href=constants.MOUREDEV_URL,
                    is_external=True,
                    font_size=Size.MEDIUM.value,
                    color=TextColor.TERTIARY.value,
                ),
            alig_item="start",
            spacing="1"
        ),
        rx.spacer(),
        rx.image(
            src="logo.png",
            alt="Logo MoureDev. Una letra \"eme\" entre dos corchetes.",
            class_name="nes-avatar is-large",
            margin_top=Size.MIDBIG.value,
        ),
        style=styles.max_width_style,
        align_items="center",
        padding_bottom=Size.BIG.value
    )