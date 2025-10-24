import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app

@pytest.mark.anyio("asyncio")
async def test_create_user_missing_name():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        payload = {"email": "sin_nombre@example.com"}
        r = await client.post("/users", json=payload)
        assert r.status_code == 422

@pytest.mark.anyio("asyncio")
async def test_create_user_invalid_email():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        payload = {"name": "Manuel", "email": "no-es-email"}
        r = await client.post("/users", json=payload)
        assert r.status_code == 422
