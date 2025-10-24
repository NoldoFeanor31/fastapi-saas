# src/app/main.py
from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.core.logging import setup_logging
from app.api.routes import users
from app.core.settings import settings
from app.core.db import init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logging()
    init_db()  #  crea tablas si no existen
    print(f" {settings.APP_NAME} iniciando...")
    yield
    print(" Aplicación finalizando...")

app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.APP_DEBUG,
    lifespan=lifespan,
)

app.include_router(users.router)

@app.get("/health")
def health_check():
    return {"status": "ok"}

