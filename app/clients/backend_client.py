import httpx

from app.config import Settings
from app.exceptions import BackendNotFoundError, BackendUnavailableError


class BackendClient:
    """Cliente HTTP para o backend real. Faz a ponte (adapter) entre o BFF e o serviço downstream."""

    def __init__(self, settings: Settings):
        self._base_url = settings.backend_base_url
        self._timeout = settings.backend_timeout_seconds

    async def create_user(self, payload: dict, correlation_id: str) -> dict:
        headers = {"X-Correlation-ID": correlation_id}
        try:
            async with httpx.AsyncClient(base_url=self._base_url, timeout=self._timeout) as client:
                response = await client.post("/users", json=payload, headers=headers)
        except httpx.RequestError as exc:
            raise BackendUnavailableError(f"Falha ao conectar no backend: {exc}") from exc

        if response.status_code == 404:
            raise BackendNotFoundError()
        response.raise_for_status()
        return response.json()

    async def get_user(self, user_id: str, correlation_id: str) -> dict:
        headers = {"X-Correlation-ID": correlation_id}
        try:
            async with httpx.AsyncClient(base_url=self._base_url, timeout=self._timeout) as client:
                response = await client.get(f"/users/{user_id}", headers=headers)
        except httpx.RequestError as exc:
            raise BackendUnavailableError(f"Falha ao conectar no backend: {exc}") from exc

        if response.status_code == 404:
            raise BackendNotFoundError()
        response.raise_for_status()
        return response.json()
