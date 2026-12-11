from sqlalchemy.ext.asyncio import AsyncSession

from bot.database.base import UserPreference
from bot.utils.i18n import DEFAULT_LANGUAGE, SUPPORTED_LANGUAGES, Language


async def get_user_language(session: AsyncSession, tg_id: int) -> Language:
    preference = await session.get(UserPreference, tg_id)
    if preference is None:
        return DEFAULT_LANGUAGE
    if preference.language == "en":
        return "en"
    if preference.language == "ru":
        return "ru"
    if preference.language == "uz":
        return "uz"
    raise ValueError(f"Unsupported language stored for Telegram user {tg_id}")


async def set_user_language(
    session: AsyncSession, tg_id: int, language: Language
) -> None:
    if language not in SUPPORTED_LANGUAGES:
        raise ValueError(f"Unsupported language: {language}")

    preference = await session.get(UserPreference, tg_id)
    if preference is None:
        session.add(UserPreference(tg_id=tg_id, language=language))
    else:
        preference.language = language
    await session.commit()
