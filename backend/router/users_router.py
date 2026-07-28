from fastapi import APIRouter, status

from ..model.users_model import UserCreate
from ..service.users_service import create_user, get_users as get_users_service
from ..core.config import ApiResponse


router = APIRouter()

@router.get("/", status_code=status.HTTP_200_OK)
def get_users():
    users = get_users_service()
    return {"users": users}


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_user_endpoint(user: UserCreate) -> ApiResponse:
    """고객 정보를 서비스에 전달하여 신규 고객을 생성합니다."""
    created_user = create_user(
        email=user.email,
        username=user.username,
        password=user.password,
        is_active=user.is_active,
    )




    return ApiResponse(
        message="고객이 생성되었습니다.",
        data={"user": created_user},
    )
