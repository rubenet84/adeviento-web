import reflex as rx
import adeviento_web.constants as constants
import adeviento_web.styles.styles as styles
from adeviento_web.styles.styles import Size, Color, TextColor
from adeviento_web.components.header_text import header_text
from adeviento_web.components.button import button
import datetime as datetime

def author() -> rx.Component:
    return rx.vstack(
        header_text(
            "like",
            "Hola, mi nombre es Brais Moure"
        ),
        rx.flex(
            rx.avatar(
                name="Brais Moure",
                size="6",
                src="avatar.jpg",
                backgroud=Color.PRIMARY.value,
                padding="2px",
                border="4px",
                border_color=Color.SECONDARY.value,
                margin_right=Size.BIG.value
            ),
            rx.vstack(
                rx.el.span(f"Soy ingeniero de software desde hace más de {experience()} años."),
                rx.el.span("En 2018 comencé a divulgar contenido sobre programación y desarrollo de software en redes sociales como ",
                           rx.el.span(
                               "@mouredev",
                               color=TextColor.ACCENT.value,
                               font_size=Size.DEFAULT.value,
                               ),
                               "."
                            ),
                rx.mobile_only(
                    rx.vstack(
                        author_buttons()
                    )
                ),
                rx.tablet_and_desktop(
                    rx.hstack(
                        author_buttons()
                    )
                ),                    
                width="100%",
                align_items="start"
            ),
            align_items="start",
            spacing="6",
            flex_direction=["column", "column", "column", "row", "row"]
        ),
        style=styles.max_width_style
    )

def author_buttons() -> rx.Component:
    return rx.box(
        button(
            "YouTube",
            constants.YOUTUBE_URL
        ),
        button(
            "Twitch",
            constants.TWITCH_URL
        ),
        button(
            "Discord",
            constants.DISCORD_URL
        ),
    )

def experience() -> int:
    return datetime.date.today().year-2010