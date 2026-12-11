from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from bot.database.base import User
from bot.keyboards.inline_profile import edit_profile_keyboard
from bot.keyboards.keyboard import get_main_menu_keyboard
from bot.states.profile_state import ProfileState
from bot.utils.i18n import Language, localized_labels, translate

router = Router()

@router.message(F.text.in_(localized_labels("menu_profile")))
async def profile_entry(
    message: Message,
    state: FSMContext,
    session: AsyncSession,
    language: Language,
):
    result = await session.execute(
        select(User).where(User.tg_id == message.from_user.id)
    )
    user = result.scalar_one_or_none()
    if user:
        await message.answer(
            f"{translate(language, 'profile_title')}\n"
            f"{translate(language, 'profile_name')}: {user.username}\n"
            f"{translate(language, 'profile_city')}: {user.city}\n"
            f"{translate(language, 'profile_hobbies')}: {user.hobbies}\n"
            f"{translate(language, 'profile_age')}: {user.age}\n\n"
            f"{translate(language, 'profile_edit_hint')}"
        )
    else:
        await message.answer(
            translate(language, "profile_create_prompt"),
            reply_markup=edit_profile_keyboard(language),
        )
        await state.set_state(ProfileState.name)

@router.callback_query(F.data == "edit_profile")
async def edit_profile(
    callback: CallbackQuery,
    state: FSMContext,
    session: AsyncSession,
    language: Language,
):
    result = await session.execute(
        select(User).where(User.tg_id == callback.from_user.id)
    )
    user = result.scalar_one_or_none()
    if not user:
        await callback.message.answer(
            translate(language, "profile_no_profile"),
            reply_markup=get_main_menu_keyboard(language),
        )
        await callback.answer()
        return
    await state.update_data(
        name=user.username,
        city=user.city,
        hobbies=user.hobbies,
        age=user.age
    )
    await callback.message.answer(translate(language, "profile_edit_prompt"))
    await state.set_state(ProfileState.name)
    await callback.answer()

@router.message(ProfileState.name)
async def process_name(message: Message, state: FSMContext, language: Language):
    name = message.text.strip()
    await state.update_data(name=name)
    await message.answer(translate(language, "profile_prompt_city"))
    await state.set_state(ProfileState.city)

@router.message(ProfileState.city)
async def process_city(message: Message, state: FSMContext, language: Language):
    city = message.text.strip()
    await state.update_data(city=city)
    await message.answer(translate(language, "profile_prompt_hobbies"))
    await state.set_state(ProfileState.hobbies)

@router.message(ProfileState.hobbies)
async def process_hobbies(message: Message, state: FSMContext, language: Language):
    hobbies = message.text.strip()
    await state.update_data(hobbies=hobbies)
    await message.answer(translate(language, "profile_prompt_age"))
    await state.set_state(ProfileState.age)

@router.message(ProfileState.age)
async def process_age(
    message: Message,
    state: FSMContext,
    session: AsyncSession,
    language: Language,
):
    try:
        age = int(message.text.strip())
    except ValueError:
        await message.answer(translate(language, "profile_invalid_age"))
        return
    await state.update_data(age=age)
    data = await state.get_data()
    result = await session.execute(
        select(User).where(User.tg_id == message.from_user.id)
    )
    user = result.scalar_one_or_none()
    if user is None:
        user = User(tg_id=message.from_user.id)
        session.add(user)
    user.username = data.get("name")
    user.city = data.get("city")
    user.hobbies = data.get("hobbies")
    user.age = data.get("age")
    await session.commit()
    await message.answer(
        f"{translate(language, 'profile_saved')}\n"
        f"{translate(language, 'profile_name')}: {user.username}\n"
        f"{translate(language, 'profile_city')}: {user.city}\n"
        f"{translate(language, 'profile_hobbies')}: {user.hobbies}\n"
        f"{translate(language, 'profile_age')}: {user.age}",
        reply_markup=get_main_menu_keyboard(language),
    )
    await state.clear()

@router.message(F.text.in_(localized_labels("cancel")))
async def cancel_profile(
    message: Message, state: FSMContext, language: Language
):
    await state.clear()
    await message.answer(
        translate(language, "profile_cancelled"),
        reply_markup=get_main_menu_keyboard(language),
    )
