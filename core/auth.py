"""회원 정보 저장과 로그인 상태를 관리합니다."""

from __future__ import annotations

import hashlib
import hmac
import os
import sqlite3
from contextlib import closing
from pathlib import Path

import streamlit as st


DB_PATH = Path(__file__).resolve().parent.parent / "users.db"
PBKDF2_ITERATIONS = 600_000


def init_state(stored_loginout: str = "logout") -> None:
    st.session_state.setdefault("loginout", stored_loginout)
    st.session_state.setdefault("login_id", "")
    st.session_state.setdefault("login_pwd", "")
    st.session_state.setdefault("user_name", "")


def _connect() -> sqlite3.Connection:
    connection = sqlite3.connect(DB_PATH)
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            user_id TEXT PRIMARY KEY,
            password_hash BLOB NOT NULL,
            salt BLOB NOT NULL,
            name TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    return connection


def register_user(user_id: str, password: str, name: str) -> tuple[bool, str]:
    """새 사용자를 저장하고 (성공 여부, 안내 문구)를 반환합니다."""
    user_id = user_id.strip()
    name = name.strip()

    if not user_id or not password or not name:
        return False, "ID, 비밀번호, 이름을 모두 입력해 주세요."
    if len(user_id) < 4:
        return False, "ID는 4자 이상이어야 합니다."
    if len(password) < 6:
        return False, "비밀번호는 6자 이상이어야 합니다."

    salt = os.urandom(16)
    password_hash = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, PBKDF2_ITERATIONS
    )

    try:
        with closing(_connect()) as connection:
            with connection:
                connection.execute(
                    """
                    INSERT INTO users (user_id, password_hash, salt, name)
                    VALUES (?, ?, ?, ?)
                    """,
                    (user_id, password_hash, salt, name),
                )
    except sqlite3.IntegrityError:
        return False, "이미 사용 중인 ID입니다."

    return True, "회원가입이 완료되었습니다. 로그인해 주세요."


def login(user_id: str | None = None, password: str | None = None) -> bool:
    """입력한 계정을 확인하고 로그인 상태를 갱신합니다."""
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

    with closing(_connect()) as connection:
        user = connection.execute(
            """
            SELECT password_hash, salt, name
            FROM users
            WHERE user_id = ?
            """,
            (user_id,),
        ).fetchone()

    if user is None:
        return False

    stored_hash, salt, name = user
    entered_hash = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, PBKDF2_ITERATIONS
    )
    if not hmac.compare_digest(stored_hash, entered_hash):
        return False

    st.session_state.loginout = "login"
    st.session_state.login_id = user_id
    st.session_state.login_pwd = ""
    st.session_state.user_name = name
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
