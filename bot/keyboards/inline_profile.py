from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from bot.utils.i18n import translate


def edit_profile_keyboard(language: str = "en") -> InlineKeyboardMarkup:
    """Return an inline keyboard for profile management.

    The keyboard contains buttons for editing the profile
    """
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=translate(language, "profile_edit_button"),
                    callback_data="edit_profile",
                )
            ],
        ]
    )
    return kb
