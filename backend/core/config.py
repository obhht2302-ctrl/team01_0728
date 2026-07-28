"""여러 API가 같은 JSON 구조로 응답하도록 공통 응답 모델을 정의합니다."""

from typing import Any

from pydantic import BaseModel


class ApiResponse(BaseModel):
    """성공 여부, 안내 문구, 실제 데이터를 하나의 응답 형식으로 묶습니다."""

    # 기본값이 True이므로 성공 응답에서는 success를 생략할 수 있습니다.
    success: bool = True
    message: str
    # API마다 데이터 형태가 다르므로 Any를 사용하고, 데이터가 없을 때는 None을 허용합니다.
    data: Any | None = None
