from typing import AsyncIterable

from sqlalchemy import MetaData
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase

from urban_catalog.infrastructure.config import Config

convention = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}


class Base(DeclarativeBase):
    metadata = MetaData(naming_convention=convention)


def get_engine(config: Config) -> AsyncEngine:
    return create_async_engine(
        config.db.url_with_driver.unicode_string(),
        echo=False,
    )


def get_sessionmaker(engine: AsyncEngine) -> async_sessionmaker:
    return async_sessionmaker(
        engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )


async def get_session(
    sessionmaker: async_sessionmaker,
) -> AsyncIterable[AsyncSession]:
    async with sessionmaker() as session:
        try:
            yield session
            await session.commit()
        except:
            await session.rollback()
            raise