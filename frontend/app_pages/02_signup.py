import re

import streamlit as st


EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
MIN_PASSWORD_LENGTH = 8


def validate_signup(
    email: str,
    username: str,
    password: str,
    password_confirm: str,
) -> list[str]:
    errors: list[str] = []

    if not email.strip():
        errors.append("이메일을 입력해 주세요.")
    elif not EMAIL_PATTERN.match(email.strip()):
        errors.append("올바른 이메일 형식으로 입력해 주세요.")

    if not username.strip():
        errors.append("아이디를 입력해 주세요.")

    if not password:
        errors.append("비밀번호를 입력해 주세요.")
    elif len(password) < MIN_PASSWORD_LENGTH:
        errors.append(
            f"비밀번호는 {MIN_PASSWORD_LENGTH}자 이상으로 입력해 주세요."
        )

    if not password_confirm:
        errors.append("비밀번호 확인을 입력해 주세요.")
    elif password != password_confirm:
        errors.append("비밀번호가 일치하지 않습니다.")

    return errors


def render_signup_form() -> None:
    left_space, form_column, right_space = st.columns([1, 1.4, 1])

    with form_column:
        st.title("회원가입")
        st.caption("쇼핑몰에서 사용할 계정 정보를 입력해 주세요.")

        with st.form("signup_form", clear_on_submit=False):
            email = st.text_input(
                "이메일",
                placeholder="example@email.com",
            )
            username = st.text_input(
                "아이디",
                placeholder="사용할 아이디 입력",
            )
            password = st.text_input(
                "비밀번호",
                type="password",
                placeholder=f"{MIN_PASSWORD_LENGTH}자 이상 입력",
            )
            password_confirm = st.text_input(
                "비밀번호 확인",
                type="password",
                placeholder="비밀번호 다시 입력",
            )
            submitted = st.form_submit_button(
                "회원가입",
                use_container_width=True,
                type="primary",
            )

        st.caption("이미 계정이 있으신가요?")
        if st.button("로그인으로 이동", use_container_width=True):
            st.switch_page("app_pages/00_login.py")

    if not submitted:
        return

    errors = validate_signup(
        email,
        username,
        password,
        password_confirm,
    )
    if errors:
        for error in errors:
            st.warning(error)
        return

    st.info("입력값 검증이 완료되었습니다. 백엔드 API 연결 후 가입됩니다.")


def main() -> None:
    render_signup_form()


main()
