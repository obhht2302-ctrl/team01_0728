import streamlit as st

from core.auth import is_logged_in, login, logout


if not is_logged_in():
    st.title("🔐 로그인")

    with st.form("login_form"):
        login_id = st.text_input("ID", key="login_id_input")
        login_pwd = st.text_input(
            "비밀번호",
            type="password",
            key="login_pwd_input",
        )
        login_submitted = st.form_submit_button(
            "로그인",
            type="primary",
            use_container_width=True,
        )

    if login_submitted:
        if login(login_id, login_pwd):
            st.success("로그인되었습니다.")
            st.rerun()
        else:
            st.error("ID 또는 비밀번호가 올바르지 않습니다.")
else:
    user_name = st.session_state.get("user_name")
    st.success(f"{user_name}님, 로그인되었습니다." if user_name else "로그인되었습니다.")
    st.button("로그아웃", on_click=logout)
