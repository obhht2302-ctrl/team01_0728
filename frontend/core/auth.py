from typing import Any

from core import api_client
from core.session import (
    clear_login_session,
    get_current_user,
    is_logged_in,
    set_login_session,
)


def _find_access_token(response: dict[str, Any]) -> str | None:
    token = response.get("access_token") or response.get("token")
    return token if isinstance(token, str) and token else None


def authenticate(login_id: str, password: str) -> dict[str, Any]:
    """로그인 API 호출 결과를 프론트엔드 세션에 저장합니다."""
    response = api_client.login(login_id, password)
    access_token = _find_access_token(response)

    if access_token is None:
        raise api_client.ApiResponseError(
            "로그인 응답에 인증 토큰이 없습니다.",
            200,
        )

    user = response.get("user")
    if not isinstance(user, dict):
        user = {"login_id": login_id}

    set_login_session(access_token, user)
    return user


def logout() -> None:
    clear_login_session()


__all__ = [
    "authenticate",
    "get_current_user",
    "is_logged_in",
    "logout",
]
