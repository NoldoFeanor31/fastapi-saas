# tests/test_users.py
from uuid import uuid4

import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app


@pytest.mark.anyio("asyncio")
async def test_create_and_get_user():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        # Email único por ejecución para evitar choques entre repeticiones de la prueba
        email = f"{uuid4().hex}@example.com"
        payload = {"name": "Manuel", "email": email}

        r = await client.post("/users", json=payload)
        assert r.status_code == 201
        created = r.json()
        user_id = created["id"]

        r = await client.get("/users")
        assert r.status_code == 200
        users = r.json()
        assert any(u["id"] == user_id for u in users)

        r = await client.get(f"/users/{user_id}")
        assert r.status_code == 200
        got = r.json()
        assert got["id"] == user_id
        assert got["email"] == payload["email"]


@pytest.mark.anyio("asyncio")
async def test_conflict_duplicate_email():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        # Genera un email y úsalo dos veces para provocar el 409 de forma controlada
        email = f"{uuid4().hex}@example.com"
        payload = {"name": "Otro", "email": email}

        r1 = await client.post("/users", json=payload)
        assert r1.status_code == 201  # la primera debe crear

        r2 = await client.post("/users", json=payload)
        assert r2.status_code == 409  # la segunda debe chocar por duplicado

