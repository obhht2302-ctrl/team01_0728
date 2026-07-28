"""로그인 API 라우터."""

from fastapi import APIRouter, HTTPException, status

from ..core.config import ApiResponse
from ..model.users_model import LoginRequest
from ..service.users_service import authenticate_user


router = APIRouter()


@router.post("/login", response_model=ApiResponse)
def login_endpoint(login_request: LoginRequest) -> ApiResponse:
    """아이디 또는 이메일과 비밀번호로 로그인합니다."""
    user = authenticate_user(login_request.login_id, login_request.password)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="ID 또는 비밀번호가 올바르지 않습니다.",
        )

    response_user = {
        "id": user["id"],
        "email": user["email"],
        "username": user["username"],
        "is_active": user["is_active"],
        "created_at": user["created_at"],
    }
    return ApiResponse(
        message="로그인되었습니다.",
        data={"user": response_user},
    )
