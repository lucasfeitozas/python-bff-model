import httpx
import respx
from fastapi.testclient import TestClient

from app.config import get_settings
from app.main import app

client = TestClient(app)


@respx.mock
def test_create_user_proxies_to_backend():
    settings = get_settings()
    respx.post(f"{settings.backend_base_url}/users").mock(
        return_value=httpx.Response(
            201,
            json={
                "id": "abc-123",
                "name": "Ada Lovelace",
                "email": "ada@example.com",
                "created_at": "2026-07-14T12:00:00+00:00",
            },
        )
    )

    response = client.post("/users", json={"name": "Ada Lovelace", "email": "ada@example.com"})

    assert response.status_code == 201
    body = response.json()
    assert body["id"] == "abc-123"
    assert response.headers["X-Correlation-ID"]


@respx.mock
def test_get_user_not_found_returns_404():
    settings = get_settings()
    respx.get(f"{settings.backend_base_url}/users/does-not-exist").mock(
        return_value=httpx.Response(404)
    )

    response = client.get("/users/does-not-exist")

    assert response.status_code == 404
    assert response.json()["error"] == "BackendNotFoundError"
