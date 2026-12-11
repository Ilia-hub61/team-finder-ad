import re
from enum import StrEnum
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

USER_NAME_MAX_LENGTH = 124
USER_SURNAME_MAX_LENGTH = 124
USER_PHONE_MAX_LENGTH = 12
USER_ABOUT_MAX_LENGTH = 256
PROJECT_NAME_MAX_LENGTH = 200
PROJECT_STATUS_MAX_LENGTH = 6

PAGE_SIZE = 12

PHONE_PATTERN = re.compile(r"(?:\+7|8)\d{10}")
PHONE_DIGITS_COUNT = 10
PHONE_COUNTRY_PREFIX = "+7"
PHONE_LOCAL_PREFIX = "8"

GITHUB_HOSTS = {"github.com", "www.github.com"}

AVATAR_SIZE = 400
AVATAR_FONT_RATIO = 0.5
AVATAR_FONT_PATH = (
    BASE_DIR / "static" / "fonts" / "Neue_Haas_Grotesk_Display_Pro_75_Bold.otf"
)


class Color(StrEnum):
    BLUE_LIGHT = "#DBEAFE"
    BLUE_DARK = "#1E3A8A"
    GREEN_LIGHT = "#DCFCE7"
    GREEN_DARK = "#14532D"
    AMBER_LIGHT = "#FEF3C7"
    AMBER_DARK = "#78350F"
    PINK_LIGHT = "#FCE7F3"
    PINK_DARK = "#831843"
    VIOLET_LIGHT = "#EDE9FE"
    VIOLET_DARK = "#4C1D95"
    ROSE_LIGHT = "#FFE4E6"
    ROSE_DARK = "#881337"
    TEAL_LIGHT = "#CCFBF1"
    TEAL_DARK = "#134E4A"
    ORANGE_LIGHT = "#FFEDD5"
    ORANGE_DARK = "#7C2D12"


AVATAR_COLORS = [
    (Color.BLUE_LIGHT, Color.BLUE_DARK),
    (Color.GREEN_LIGHT, Color.GREEN_DARK),
    (Color.AMBER_LIGHT, Color.AMBER_DARK),
    (Color.PINK_LIGHT, Color.PINK_DARK),
    (Color.VIOLET_LIGHT, Color.VIOLET_DARK),
    (Color.ROSE_LIGHT, Color.ROSE_DARK),
    (Color.TEAL_LIGHT, Color.TEAL_DARK),
    (Color.ORANGE_LIGHT, Color.ORANGE_DARK),
]
