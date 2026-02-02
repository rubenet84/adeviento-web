import reflex as rx
from .fonts import Font
from .colors import Color, TextColor
from enum import Enum

MAX_WIDTH = "1000px"
FLEX_DIRECTION = ["column", "column", "column", "row", "row"]

class SizeEM(Enum):
    ZERO = "0px !important"
    SMALL = "0.5em"
    MEDIUM = "0.8em"
    DEFAULT = "1em"
    BIG = "2em"
    BUTTON = "2.75em"
    VERY_BIG = "4em"

class Size(Enum):
    ZERO ="0px !important"
    SMALL = "0.5em"
    MEDIUM = "0.8em"
    DEFAULT ="1em"
    BIG = "2em"
    MIDBIG = "2.9em"
    VERY_BIG = "4em"

STYLESHEETS = [
    "https://unpkg.com/nes.css@latest/css/nes.min.css",
    "https://fonts.googleapis.com/css?family=Press+Start+2P&display=swap"
]

BASE_STYLE = {
    "font_family": Font.DEFAULT.value,
    "color": TextColor.PRIMARY.value,
    "background": Color.PRIMARY.value,
    rx.heading: {
        "font_family": Font.DEFAULT.value,
        "color": TextColor.ACCENT.value
    },
    rx.link: {
        "text_decoration": "none",
        "_hover": {
            "color": TextColor.ACCENT.value,
            "text_decoration": "none"
        },
    }
}


max_width_style = dict(
    align_items="start",
    max_width=MAX_WIDTH,
    padding_x=Size.BIG.value,
    width="100%"
)