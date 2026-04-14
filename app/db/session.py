from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.core.config import settings

# формируем url для подключения к sqlite
DATABASE_URL = f"sqlite+aiosqlite:///{settings.sqlite_path}"

# создаем движок и фабрику сессий
engine = create_async_engine(DATABASE_URL, echo=False)
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)
