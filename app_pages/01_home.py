import streamlit as st
from core.auth import is_logged_in


st.title("🏠 홈")

if is_logged_in() == True:
    st.info(f"{st.session_state.login_id} 로그인 상태입니다.")

st.info("2팀 쇼핑몰에 오신 것을 환영합니다!")

st.write("왼쪽 메뉴에서 보고 싶은 화면을 선택해 보세요.")
