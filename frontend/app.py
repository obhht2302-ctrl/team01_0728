from pathlib import Path

import streamlit as st

from core.session import initialize_session


FRONTEND_DIR = Path(__file__).resolve().parent

st.set_page_config(
    page_title="Team02 Mini Shopping Mall",
    page_icon="🛍️",
    layout="wide",
)

initialize_session()

home_page = st.Page(
    FRONTEND_DIR / "app_pages" / "01_home.py",
    title="홈",
    icon="🏠",
    default=True,
)
login_page = st.Page(
    FRONTEND_DIR / "app_pages" / "00_login.py",
    title="로그인",
    icon="🔐",
)
signup_page = st.Page(
    FRONTEND_DIR / "app_pages" / "02_signup.py",
    title="회원가입",
    icon="✍️",
)

navigation = st.navigation([home_page, login_page, signup_page])
navigation.run()
