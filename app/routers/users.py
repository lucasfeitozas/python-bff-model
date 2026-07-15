from fastapi import APIRouter, Depends

from app.dependencies import get_correlation_id, get_user_service
from app.schemas.user import UserCreateRequest, UserResponse
from app.services.user_service import UserService

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", response_model=UserResponse, status_code=201)
async def create_user(
    payload: UserCreateRequest,
    service: UserService = Depends(get_user_service),
    correlation_id: str = Depends(get_correlation_id),
) -> UserResponse:
    return await service.create_user(payload, correlation_id)


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: str,
    service: UserService = Depends(get_user_service),
    correlation_id: str = Depends(get_correlation_id),
) -> UserResponse:
    return await service.get_user(user_id, correlation_id)
