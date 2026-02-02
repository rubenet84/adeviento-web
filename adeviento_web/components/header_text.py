import reflex as rx
from adeviento_web.styles.styles import SizeEM, Size, TextColor

def header_text(icon:str, text:str, dark=True) -> rx.Component:
    return rx.hstack(
        rx.box(
            class_name=f"nes-icon is-medium {icon}"
        ),
        rx.heading(
            text,
            size="4",
            color=TextColor.ACCENT.value if dark else TextColor.SECONDARY.value,
        ),
        spacing="5",
        padding_bottom=SizeEM.BUTTON.value,
        margin_top=Size.SMALL.value,
        align="center"
    )