import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.infrastructure.database.connection import create_db_and_tables
from app.presentation.routers import categories, posts


logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    logger.info("       -> Приложение запускается. Создаем базу данных...")
    await create_db_and_tables()
    logger.info("       -> База данных инициализирована.")
    yield
    logger.info("       -> Приложение завершает работу.")


app = FastAPI(title="My Blog API - Clean Architecture", lifespan=lifespan)

# Подключение роутеров
app.include_router(categories.router)
app.include_router(posts.router)


@app.get("/")
async def root() -> dict[str, str]:
    return {"message": "Welcome to My Blog API! Check /docs for OpenAPI documentation."}
