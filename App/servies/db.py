from sqlalchemy.ext.asyncio import (
    async_sessionmaker,
    create_async_engine
)

from App.settings import settings

DATABASE_URL = settings.get("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL is missing")

engine = create_async_engine(DATABASE_URL, echo=True)

SessionLocal = async_sessionmaker(engine)