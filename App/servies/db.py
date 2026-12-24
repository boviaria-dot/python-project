from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy import text

DATABASE_URL = "postgresql+asyncpg://Abolfazl:a.1383boveiri@localhost:5432/PROJECT01"

engine = create_async_engine(DATABASE_URL, echo=True)

SessionLocal = async_sessionmaker(engine)



       
