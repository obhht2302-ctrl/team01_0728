import streamlit as st

from core.auth import register_user


st.title("📝 회원가입")
st.write("회원 정보를 입력해 주세요.")

with st.form("signup_form", clear_on_submit=True):
    signup_email = st.text_input(
        "이메일",
        placeholder="이메일을 입력하세요.",
    )
    signup_username = st.text_input(
        "ID",
        placeholder="사용할 ID를 입력하세요.",
    )
    signup_pwd = st.text_input(
        "비밀번호",
        type="password",
        placeholder="6자 이상의 비밀번호를 입력하세요.",
    )
    signup_submitted = st.form_submit_button(
        "회원가입",
        type="primary",
        use_container_width=True,
    )

if signup_submitted:
    success, message = register_user(
        signup_email,
        signup_username,
        signup_pwd,
    )
    if success:
        st.success(message)
        st.page_link("app_pages/00_login.py", label="로그인하러 가기", icon="🔐")
    else:
        st.warning(message)
