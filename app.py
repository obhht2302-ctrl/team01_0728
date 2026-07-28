"""초보자를 위한 가장 간단한 Streamlit 멀티페이지 앱입니다."""

import streamlit as st

from core.auth import init_state, is_logged_in, logout


st.set_page_config(
    page_title="Layout",
    page_icon="🌱",
    layout="wide",
)

init_state()

# 프론트엔드 변수 만들기
home_page = st.Page("app_pages/01_home.py", title="홈", icon="🏠", default=True)
login_page = st.Page("app_pages/00_login.py", title="로그인", icon="🔐")
signup_page = st.Page("app_pages/02_signup.py", title="회원가입", icon="📝")
health_page = st.Page("app_pages/03_health.py", title="서버 점검", icon="🌤️")
products_page = st.Page("app_pages/06_products.py", title="상품", icon="🌤️")
cart_page = st.Page("app_pages/04_cart.py", title="장바구니", icon="🌤️")
dashboard_page = st.Page("app_pages/05_dashboard.py", title="대시보드", icon="🌤️")

if st.session_state.loginout == "login":
    # 로그인 했을 때 나타날 항목
    pages = [
        home_page,
        products_page,
        cart_page,
        dashboard_page,
        health_page
    ]
else:
    pages = [home_page, login_page, signup_page]


navigation = st.navigation(pages, position="hidden")

with st.sidebar:
    st.page_link(home_page)

    if st.session_state.loginout == "login":
        st.button("LOGOUT", on_click=logout, use_container_width=True)
        st.page_link(health_page)
        st.page_link(products_page)
        st.page_link(cart_page)
        st.page_link(dashboard_page)
    else:
        st.page_link(login_page)
        st.page_link(signup_page)

        
        


navigation.run()
