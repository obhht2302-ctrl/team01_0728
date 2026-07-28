from typing import Any

from pydantic import BaseModel


class ApiResponse(BaseModel):
    """API에서 공통으로 사용하는 예시 응답 형식입니다."""

    success: bool = True
    message: str
    data: Any | None = None
