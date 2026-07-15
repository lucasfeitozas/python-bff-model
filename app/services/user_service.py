from app.clients.backend_client import BackendClient
from app.schemas.user import UserCreateRequest, UserResponse


class UserService:
    """Orquestra a chamada ao backend e adapta o payload para o formato que o frontend espera."""

    def __init__(self, backend_client: BackendClient):
        self._backend_client = backend_client

    async def create_user(self, payload: UserCreateRequest, correlation_id: str) -> UserResponse:
        backend_response = await self._backend_client.create_user(
            payload.model_dump(), correlation_id
        )
        return UserResponse(**backend_response)

    async def get_user(self, user_id: str, correlation_id: str) -> UserResponse:
        backend_response = await self._backend_client.get_user(user_id, correlation_id)
        return UserResponse(**backend_response)
