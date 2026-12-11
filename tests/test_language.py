from __future__ import annotations

import unittest
from datetime import datetime
from string import Formatter
from unittest.mock import AsyncMock

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.methods import SendMessage
from aiogram.types import CallbackQuery, Chat, Message, Update, User
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from bot.database.base import Base
from bot.handlers.language import router as language_router
from bot.keyboards.chart_kb import chart_type_for_label, get_chart_type_keyboard
from bot.keyboards.keyboard import get_main_menu_keyboard
from bot.middlewares.language import LanguageMiddleware
from bot.middlewares.session import DbSessionMiddleware
from bot.services.language import get_user_language, set_user_language
from bot.utils.i18n import SUPPORTED_LANGUAGES, TRANSLATIONS, translate


class LanguageTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self) -> None:
        self.engine = create_async_engine("sqlite+aiosqlite:///:memory:")
        async with self.engine.begin() as connection:
            await connection.run_sync(Base.metadata.create_all)
        self.session_factory = async_sessionmaker(self.engine, expire_on_commit=False)

    async def asyncTearDown(self) -> None:
        await self.engine.dispose()

    async def test_language_preference_defaults_and_persists(self) -> None:
        async with self.session_factory() as session:
            self.assertEqual(await get_user_language(session, 1001), "en")
            await set_user_language(session, 1001, "ru")

        async with self.session_factory() as session:
            self.assertEqual(await get_user_language(session, 1001), "ru")
            await set_user_language(session, 1001, "uz")

        async with self.session_factory() as session:
            self.assertEqual(await get_user_language(session, 1001), "uz")

    async def test_translations_and_keyboards_cover_supported_languages(self) -> None:
        english_keys = set(TRANSLATIONS["en"])
        for language in SUPPORTED_LANGUAGES:
            self.assertEqual(set(TRANSLATIONS[language]), english_keys)
            for message in TRANSLATIONS[language].values():
                fields = {
                    field
                    for _, field, _, _ in Formatter().parse(message)
                    if field is not None
                }
                message.format(**{field: "value" for field in fields})

            menu = get_main_menu_keyboard(language)
            self.assertEqual(
                menu.keyboard[1][1].text,
                translate(language, "menu_language"),
            )
            chart_keyboard = get_chart_type_keyboard(language)
            self.assertEqual(
                chart_type_for_label(chart_keyboard.keyboard[0][0].text, language),
                "temperature_hourly",
            )

    async def test_language_callback_localizes_following_updates(self) -> None:
        bot = Bot(token="123456:ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghi")
        bot.session.make_request = AsyncMock(return_value=None)
        dispatcher = Dispatcher(storage=MemoryStorage())
        dispatcher.update.middleware(DbSessionMiddleware(self.session_factory))
        dispatcher.update.middleware(LanguageMiddleware())
        dispatcher.include_router(language_router)

        user = User(id=456, is_bot=False, first_name="Tester")
        chat = Chat(id=123, type="private")
        now = datetime.now()
        await dispatcher.feed_update(
            bot,
            Update(
                update_id=1,
                message=Message(
                    message_id=1,
                    date=now,
                    chat=chat,
                    from_user=user,
                    text="/language",
                ),
            ),
        )

        callback_message = Message(
            message_id=2,
            date=now,
            chat=chat,
            from_user=user,
            text="",
        )
        await dispatcher.feed_update(
            bot,
            Update(
                update_id=2,
                callback_query=CallbackQuery(
                    id="callback-1",
                    from_user=user,
                    chat_instance="chat",
                    message=callback_message,
                    data="language:ru",
                ),
            ),
        )
        await dispatcher.feed_update(
            bot,
            Update(
                update_id=3,
                message=Message(
                    message_id=3,
                    date=now,
                    chat=chat,
                    from_user=user,
                    text="/language",
                ),
            ),
        )

        sent_messages = [
            call.args[1]
            for call in bot.session.make_request.await_args_list
            if isinstance(call.args[1], SendMessage)
        ]
        sent_texts = [method.text for method in sent_messages]
        self.assertIn("Язык изменён на Русский.", sent_texts)
        self.assertEqual(sent_texts[-1], "Выберите язык:")
        await bot.session.close()
