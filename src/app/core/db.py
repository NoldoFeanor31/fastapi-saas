# src/app/core/db.py
from typing import Iterator
from sqlmodel import SQLModel, create_engine, Session
from sqlalchemy.engine import Engine

from app.core.settings import settings

def _is_sqlite(url: str) -> bool:
    return url.startswith("sqlite")

# Para SQLite en local: evita el error de threads
engine: Engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False} if _is_sqlite(settings.DATABASE_URL) else {},
)

def init_db() -> None:
    """Crea tablas si no existen."""
    SQLModel.metadata.create_all(engine)

def get_session() -> Iterator[Session]:
    """Dependencia de FastAPI para inyectar sesiones."""
    with Session(engine) as session:
        yield session
