from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

from bot.utils.i18n import translate


POPULAR_CITIES = [
    "Tashkent",
    "Moscow",
    "London",
    "New York",
    "Tokyo",
    "Paris",
    "Dubai",
]


def make_city_keyboard(language: str = "en") -> ReplyKeyboardMarkup:
    """Return a reply keyboard populated with popular city choices.

    The keyboard contains one button per popular city and additional
    'Other city' and 'Cancel' actions.
    """
    kb = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=c)] for c in POPULAR_CITIES]
        + [
            [KeyboardButton(text=translate(language, "other_city"))],
            [KeyboardButton(text=translate(language, "cancel"))],
        ],
        resize_keyboard=True,
    )
    return kb


city_keyboard = make_city_keyboard()
