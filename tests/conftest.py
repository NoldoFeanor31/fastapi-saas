# tests/conftest.py
import pytest
from httpx import AsyncClient, ASGITransport
from sqlmodel import SQLModel, create_engine, Session
from sqlalchemy.pool import StaticPool

from app.main import app
from app.core.db import get_session
from app.models.user import User  # asegura que el modelo esté importado para metadata

# Engine en memoria (persistente durante el proceso de tests)
test_engine = create_engine(
    "sqlite://",  # memoria
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,  # importante para que persista la misma "memoria"
)

# Crea tablas una vez
SQLModel.metadata.create_all(test_engine)

def override_get_session():
    with Session(test_engine) as session:
        yield session

# Override de la dependencia global
app.dependency_overrides[get_session] = override_get_session

@pytest.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as c:
        yield c
