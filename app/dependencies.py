from fastapi import Request

from app.clients.backend_client import BackendClient
from app.config import get_settings
from app.services.user_service import UserService


def get_backend_client() -> BackendClient:
    return BackendClient(get_settings())


def get_user_service() -> UserService:
    return UserService(get_backend_client())


def get_correlation_id(request: Request) -> str:
    return request.state.correlation_id
