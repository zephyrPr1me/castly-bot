from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

DATABASE_URL = "sqlite+aiosqlite:///./db.sqlite3"

# Создаем движок
engine = create_async_engine(DATABASE_URL, echo=True)

# Фабрика сессий
async_session = async_sessionmaker(engine, expire_on_commit=False)

class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    tg_id: Mapped[int] = mapped_column(unique=True)
    username: Mapped[str | None] = mapped_column(nullable=True)
    city: Mapped[str | None] = mapped_column(nullable=True)
    age: Mapped[int | None] = mapped_column(nullable=True)
    hobbies: Mapped[str | None] = mapped_column(nullable=True)


class UserPreference(Base):
    __tablename__ = "user_preferences"

    tg_id: Mapped[int] = mapped_column(primary_key=True)
    language: Mapped[str] = mapped_column(default="en", server_default="en")



async def proceed_schemas():
    """Create database tables defined on the SQLAlchemy `Base` metadata.

    This function is intended to be called at application startup to ensure
    that the SQLite schema exists before the bot starts handling requests.
    """
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
