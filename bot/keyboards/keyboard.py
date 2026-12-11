from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

from bot.utils.i18n import translate


def get_main_menu_keyboard(language: str = "en") -> ReplyKeyboardMarkup:
    """Build and return the main reply keyboard used in the bot.

    The keyboard contains weather, chart, profile, and language actions.
    """
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text=translate(language, "menu_weather")),
                KeyboardButton(text=translate(language, "menu_charts")),
            ],
            [
                KeyboardButton(text=translate(language, "menu_profile")),
                KeyboardButton(text=translate(language, "menu_language")),
            ],
        ],
        resize_keyboard=True,
    )
    return kb
