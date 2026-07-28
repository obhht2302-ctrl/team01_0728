
import streamlit as st

from core.api_client import ApiConnectionError, ApiResponseError
from core.auth import authenticate, get_current_user, is_logged_in, logout
from core.config import MOCK_LOGIN_ID, MOCK_PASSWORD, USE_MOCK_AUTH
from core.session import initialize_session


def validate_login(login_id: str, password: str) -> str | None:
    if not login_id.strip():
        return "아이디 또는 이메일을 입력해 주세요."
    if not password:
        return "비밀번호를 입력해 주세요."
    return None


def render_logged_in() -> None:
    user = get_current_user() or {}
    display_name = user.get("username") or user.get("login_id") or "사용자"

    st.success(f"{display_name}님, 로그인되었습니다.")
    if st.button("홈으로 이동", use_container_width=True, type="primary"):
        st.switch_page("app_pages/01_home.py")
    if st.button("로그아웃", use_container_width=True):
        logout()
        st.switch_page("app_pages/01_home.py")


def render_login_form() -> None:
    left_space, form_column, right_space = st.columns([1, 1.4, 1])

    with form_column:
        st.title("로그인")
        st.caption("쇼핑을 시작하려면 계정에 로그인해 주세요.")
        if USE_MOCK_AUTH:
            st.info(
                f"임시 계정: 아이디 `{MOCK_LOGIN_ID}` / "
                f"비밀번호 `{MOCK_PASSWORD}`"
            )

        with st.form("login_form", clear_on_submit=False):
            login_id = st.text_input(
                "아이디 또는 이메일",
                placeholder="아이디 또는 이메일 입력",
            )
            password = st.text_input(
                "비밀번호",
                type="password",
                placeholder="비밀번호 입력",
            )
            submitted = st.form_submit_button(
                "로그인",
                use_container_width=True,
                type="primary",
            )

        st.caption("아직 계정이 없으신가요?")
        if st.button("회원가입", use_container_width=True):
            st.switch_page("app_pages/02_signup.py")

    if not submitted:
        return

    validation_error = validate_login(login_id, password)
    if validation_error:
        st.warning(validation_error)
        return

    try:
        with st.spinner("로그인 중입니다..."):
            authenticate(login_id.strip(), password)
    except ApiConnectionError as exc:
        st.error(str(exc))
    except ApiResponseError as exc:
        if exc.status_code in (401, 403):
            st.error("아이디 또는 비밀번호가 올바르지 않습니다.")
        else:
            st.error(str(exc))
    else:
        st.switch_page("app_pages/01_home.py")


def main() -> None:
    initialize_session()

    if is_logged_in():
        render_logged_in()
    else:
        render_login_form()


main()
