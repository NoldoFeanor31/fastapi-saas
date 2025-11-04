# tests/test_users.py
from uuid import uuid4
import pytest

@pytest.mark.anyio("asyncio")
async def test_create_and_get_user(client):
    email = f"{uuid4().hex}@example.com"
    payload = {"name": "Manuel", "email": email}

    r = await client.post("/users", json=payload)
    assert r.status_code == 201
    user_id = r.json()["id"]

    r = await client.get("/users")
    assert r.status_code == 200
    assert any(u["id"] == user_id for u in r.json())

    r = await client.get(f"/users/{user_id}")
    assert r.status_code == 200
    assert r.json()["email"] == email

@pytest.mark.anyio("asyncio")
async def test_conflict_duplicate_email(client):
    email = f"{uuid4().hex}@example.com"
    payload = {"name": "Otro", "email": email}

    r1 = await client.post("/users", json=payload)
    assert r1.status_code == 201

    r2 = await client.post("/users", json=payload)
    assert r2.status_code == 409
