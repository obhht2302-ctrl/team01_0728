from typing import Any

import streamlit as st


SESSION_DEFAULTS = {
    "access_token": None,
    "user": None,
    "is_authenticated": False,
}


def initialize_session() -> None:
    """로그인에 필요한 세션 키를 최초 한 번만 생성합니다."""
    for key, default_value in SESSION_DEFAULTS.items():
        if key not in st.session_state:
            st.session_state[key] = default_value


def set_login_session(access_token: str, user: dict[str, Any] | None = None) -> None:
    st.session_state.access_token = access_token
    st.session_state.user = user or {}
    st.session_state.is_authenticated = True


def clear_login_session() -> None:
    for key, default_value in SESSION_DEFAULTS.items():
        st.session_state[key] = default_value


def get_access_token() -> str | None:
    initialize_session()
    return st.session_state.access_token


def get_current_user() -> dict[str, Any] | None:
    initialize_session()
    return st.session_state.user


def is_logged_in() -> bool:
    initialize_session()
    return bool(
        st.session_state.is_authenticated and st.session_state.access_token
    )
