# imports
from __future__ import annotations

from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.ext.asyncio import async_sessionmaker


from app.backend.config import db_settings

from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy.orm import DeclarativeBase


# engine & session
engine = create_async_engine(
    db_settings.DATABASE_URL_asyncpg,
    echo=True)

async_session = async_sessionmaker(engine, expire_on_commit=False)

class Base(AsyncAttrs, DeclarativeBase):
    pass


# initializing the database
async def init_db() -> None:
    async with engine.begin() as conn:
        pass
