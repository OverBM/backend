import pytest
from httpx import AsyncClient, ASGITransport
from src.main import app


@pytest.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url='http://test') as ac:
        yield ac


@pytest.mark.asyncio
async def test_listar_personas(client: AsyncClient):
    response = await client.get('/api/personas')
    assert response.status_code == 200
    assert isinstance(response.json(), list)
