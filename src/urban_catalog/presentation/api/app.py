from contextlib import asynccontextmanager

from environs import Env
from fastapi import FastAPI

from urban_catalog.infrastructure.config import get_config
from urban_catalog.infrastructure.database.sql.core import (
    get_engine,
    get_session,
    get_sessionmaker,
)
from urban_catalog.presentation.api.db_depends import get_session_stub
from urban_catalog.presentation.api.routes import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield


def create_app() -> FastAPI:
    """Создать и настроить приложение FastAPI"""

    env = Env()
    env.read_env()

    config = get_config(env=env)
    sessionmaker = get_sessionmaker(engine=get_engine(config=config))

    async def _get_session():
        async for session in get_session(sessionmaker=sessionmaker):
            yield session

    app = FastAPI(
        title="Urban Catalog",
        version="1.0.0",
        lifespan=lifespan,
    )
    app.include_router(router=router)
    app.dependency_overrides[get_session_stub] = _get_session
    return app

