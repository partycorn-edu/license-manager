"""Сервис лицензий (api)."""
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from sqlalchemy import text

from api.routers import router
from common.db import engine, init_db

logging.basicConfig(level=logging.INFO)


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="Licenses API", lifespan=lifespan)
app.include_router(router)


@app.get("/health")
@app.get("/api/health")  # второй адрес нужен, чтобы проверять сервис через gateway
def health():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
    except Exception:
        raise HTTPException(503, "БД недоступна")
    return {"status": "ok", "service": "api"}
