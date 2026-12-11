from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import (
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
)
from sqlalchemy.ext.asyncio import AsyncSession

from bot.keyboards.keyboard import get_main_menu_keyboard
from bot.services.language import set_user_language
from bot.utils.i18n import (
    LANGUAGE_NAMES,
    SUPPORTED_LANGUAGES,
    Language,
    localized_labels,
    translate,
)

router = Router()


def get_language_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=LANGUAGE_NAMES[language],
                    callback_data=f"language:{language}",
                )
            ]
            for language in SUPPORTED_LANGUAGES
        ]
    )


@router.message(Command("language"))
@router.message(F.text.in_(localized_labels("menu_language")))
async def cmd_language(message: Message, language: Language) -> None:
    await message.answer(
        translate(language, "language_prompt"),
        reply_markup=get_language_keyboard(),
    )


@router.callback_query(F.data.startswith("language:"))
async def choose_language(
    callback: CallbackQuery,
    session: AsyncSession,
    state: FSMContext,
    language: Language,
) -> None:
    language_code = (callback.data or "").partition(":")[2]
    selected_language = next(
        (supported for supported in SUPPORTED_LANGUAGES if supported == language_code),
        None,
    )
    if selected_language is None:
        await callback.answer(
            translate(language, "language_invalid"),
            show_alert=True,
        )
        return

    await set_user_language(session, callback.from_user.id, selected_language)
    await state.clear()
    await callback.answer()
    if callback.message:
        await callback.message.answer(
            translate(
                selected_language,
                "language_saved",
                language_name=LANGUAGE_NAMES[selected_language],
            ),
            reply_markup=get_main_menu_keyboard(selected_language),
        )
