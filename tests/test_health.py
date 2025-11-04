import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app  # sin 'src' y sin manipular sys.path


@pytest.mark.anyio("asyncio")  # fuerza backend asyncio
async def test_health() -> None:
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        resp = await ac.get("/health")

    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}
    
@pytest.mark.anyio("asyncio")
async def test_health(client):
    r = await client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}

