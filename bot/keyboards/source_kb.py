from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

from bot.utils.i18n import translate


def make_source_keyboard(language: str = "en") -> ReplyKeyboardMarkup:
    """Return a simple keyboard allowing the user to pick a weather source.

    Currently this contains a placeholder option and a 'Cancel' action.
    """
    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Open-Meteo")],
            [KeyboardButton(text=translate(language, "source_other"))],
            [KeyboardButton(text=translate(language, "cancel"))],
        ],
        resize_keyboard=True,
    )
    return kb

source_keyboard = make_source_keyboard()
