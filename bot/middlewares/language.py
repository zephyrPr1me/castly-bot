from collections.abc import Awaitable, Callable
from typing import Any

from aiogram import BaseMiddleware
from aiogram.types import CallbackQuery, Message, TelegramObject, Update
from sqlalchemy.ext.asyncio import AsyncSession

from bot.services.language import get_user_language
from bot.utils.i18n import DEFAULT_LANGUAGE


class LanguageMiddleware(BaseMiddleware):
    """Inject the current user's saved language into each update."""

    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any],
    ) -> Any:
        user_id = self._get_user_id(event)
        session = data.get("session")
        if user_id is not None and isinstance(session, AsyncSession):
            data["language"] = await get_user_language(session, user_id)
        else:
            data["language"] = DEFAULT_LANGUAGE
        return await handler(event, data)

    @staticmethod
    def _get_user_id(event: TelegramObject) -> int | None:
        if isinstance(event, Update):
            if event.message and event.message.from_user:
                return event.message.from_user.id
            if event.callback_query:
                return event.callback_query.from_user.id
        elif isinstance(event, (Message, CallbackQuery)) and event.from_user:
            return event.from_user.id
        return None
