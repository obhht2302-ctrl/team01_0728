from typing import Any

import httpx

from core.config import (
    API_BASE_URL,
    API_TIMEOUT,
    HEALTH_ENDPOINT,
    LOGIN_ENDPOINT,
    MOCK_LOGIN_ID,
    MOCK_PASSWORD,
    USE_MOCK_AUTH,
)
from core.session import get_access_token


class ApiError(Exception):
    """화면에 표시할 수 있는 API 오류입니다."""


class ApiConnectionError(ApiError):
    """백엔드 서버에 연결할 수 없을 때 발생합니다."""


class ApiResponseError(ApiError):
    def __init__(self, message: str, status_code: int) -> None:
        super().__init__(message)
        self.status_code = status_code


def _extract_error_message(response: httpx.Response) -> str:
    try:
        data = response.json()
    except ValueError:
        return "서버가 요청을 처리하지 못했습니다."

    if isinstance(data, dict):
        detail = data.get("detail") or data.get("message") or data.get("error")
        if isinstance(detail, str):
            return detail

    return "서버가 요청을 처리하지 못했습니다."


def request(
    method: str,
    endpoint: str,
    *,
    include_auth: bool = False,
    **kwargs: Any,
) -> Any:
    headers = dict(kwargs.pop("headers", {}))

    if include_auth:
        access_token = get_access_token()
        if access_token:
            headers["Authorization"] = f"Bearer {access_token}"

    try:
        response = httpx.request(
            method=method,
            url=f"{API_BASE_URL}{endpoint}",
            headers=headers,
            timeout=API_TIMEOUT,
            **kwargs,
        )
    except httpx.TimeoutException as exc:
        raise ApiConnectionError(
            "서버 응답 시간이 초과되었습니다. 잠시 후 다시 시도해 주세요."
        ) from exc
    except httpx.RequestError as exc:
        raise ApiConnectionError(
            "백엔드 서버에 연결할 수 없습니다. 서버 실행 상태를 확인해 주세요."
        ) from exc

    if response.is_error:
        raise ApiResponseError(
            _extract_error_message(response),
            response.status_code,
        )

    if response.status_code == 204 or not response.content:
        return None

    try:
        return response.json()
    except ValueError as exc:
        raise ApiResponseError(
            "서버 응답 형식이 올바르지 않습니다.",
            response.status_code,
        ) from exc


def login(login_id: str, password: str) -> dict[str, Any]:
    if USE_MOCK_AUTH:
        if login_id != MOCK_LOGIN_ID or password != MOCK_PASSWORD:
            raise ApiResponseError(
                "임시 로그인 아이디 또는 비밀번호가 올바르지 않습니다.",
                401,
            )

        return {
            "access_token": "mock-access-token",
            "token_type": "bearer",
            "user": {
                "id": 1,
                "username": MOCK_LOGIN_ID,
                "email": "demo@example.com",
            },
        }

    # TODO(BACKEND): 요청 필드명이 email/username 등으로 확정되면 여기만 수정합니다.
    result = request(
        "POST",
        LOGIN_ENDPOINT,
        json={"login_id": login_id, "password": password},
    )

    if not isinstance(result, dict):
        raise ApiResponseError("로그인 응답 형식이 올바르지 않습니다.", 200)

    return result


def check_health() -> dict[str, Any]:
    result = request("GET", HEALTH_ENDPOINT)
    if isinstance(result, dict):
        return result
    return {"status": "ok"}
