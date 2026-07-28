"""회원 정보 저장과 로그인 상태를 관리합니다."""

from __future__ import annotations

import os

import httpx
import streamlit as st


BACKEND_API_URL = os.getenv("BACKEND_API_URL", "http://127.0.0.1:8000").rstrip("/")


def init_state(stored_loginout: str = "logout") -> None:
    st.session_state.setdefault("loginout", stored_loginout)
    st.session_state.setdefault("login_id", "")
    st.session_state.setdefault("login_pwd", "")
    st.session_state.setdefault("user_name", "")


def register_user(email: str, username: str, password: str) -> tuple[bool, str]:
    """백엔드 API에 새 사용자를 등록합니다."""
    email = email.strip().lower()
    username = username.strip()

    if not email or not username or not password:
        return False, "이메일, ID, 비밀번호를 모두 입력해 주세요."
    if len(username) < 4:
        return False, "ID는 4자 이상이어야 합니다."
    if len(password) < 6:
        return False, "비밀번호는 6자 이상이어야 합니다."

    try:
        response = httpx.post(
            f"{BACKEND_API_URL}/users/",
            json={
                "email": email,
                "username": username,
                "password": password,
                "is_active": True,
            },
            timeout=5.0,
        )
    except httpx.RequestError:
        return False, "백엔드 서버에 연결할 수 없습니다."

    if response.status_code != 201:
        try:
            message = response.json().get("detail")
        except (TypeError, ValueError):
            message = None
        return False, message or "회원가입에 실패했습니다."

    return True, "회원가입이 완료되었습니다. 로그인해 주세요."


def login(user_id: str | None = None, password: str | None = None) -> bool:
    """백엔드 API에서 계정을 확인하고 로그인 상태를 갱신합니다."""
    user_id = (
        user_id
        if user_id is not None
        else st.session_state.get("login_id_input", "")
    ).strip()
    password = (
        password
        if password is not None
        else st.session_state.get("login_pwd_input", "")
    )

    try:
        response = httpx.post(
            f"{BACKEND_API_URL}/auth/login",
            json={"login_id": user_id, "password": password},
            timeout=5.0,
        )
    except httpx.RequestError:
        return False

    if response.status_code != 200:
        return False

    try:
        user = response.json()["data"]["user"]
        username = user["username"]
    except (KeyError, TypeError, ValueError):
        return False

    if not isinstance(username, str) or not username:
        return False

    st.session_state.loginout = "login"
    st.session_state.login_id = username
    st.session_state.login_pwd = ""
    st.session_state.user_name = username
    return True


def logout() -> None:
    st.session_state.loginout = "logout"
    st.session_state.login_id = ""
    st.session_state.login_pwd = ""
    st.session_state.user_name = ""
    st.session_state.pop("login_id_input", None)
    st.session_state.pop("login_pwd_input", None)


def is_logged_in() -> bool:
    return st.session_state.get("loginout") == "login"
