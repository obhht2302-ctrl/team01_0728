from pathlib import Path

import streamlit as st

from core.session import initialize_session, is_logged_in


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
products_page = st.Page(
    FRONTEND_DIR / "app_pages" / "03_products.py",
    title="상품",
    icon="🛍️",
)
cart_page = st.Page(
    FRONTEND_DIR / "app_pages" / "04_cart.py",
    title="장바구니",
    icon="🛒",
)
dashboard_page = st.Page(
    FRONTEND_DIR / "app_pages" / "05_dashboard.py",
    title="대시보드",
    icon="📊",
)

pages = [home_page, products_page]
if is_logged_in():
    pages.extend([cart_page, dashboard_page])
else:
    pages.extend([login_page, signup_page])

navigation = st.navigation(pages)
navigation.run()
