
import streamlit as st

from core.api_client import ApiConnectionError, ApiResponseError, check_health
from core.auth import get_current_user, is_logged_in, logout
from core.session import initialize_session


def get_display_name() -> str:
    user = get_current_user() or {}
    return (
        user.get("username")
        or user.get("name")
        or user.get("login_id")
        or "사용자"
    )


def render_header() -> None:
    title_column, action_column = st.columns([4, 1])

    with title_column:
        st.title("🛍️ Team02 Mini Shopping Mall")
        st.write("상품을 둘러보고 원하는 상품을 장바구니에 담아보세요.")

    with action_column:
        if is_logged_in():
            st.write(f"**{get_display_name()}님**")
            if st.button("로그아웃", use_container_width=True):
                logout()
                st.rerun()
        elif st.button("로그인", use_container_width=True, type="primary"):
            st.switch_page("app_pages/00_login.py")


def render_features() -> None:
    st.subheader("주요 기능")
    product_column, cart_column, dashboard_column = st.columns(3)

    with product_column:
        with st.container(border=True):
            st.markdown("### 🔎 상품 찾기")
            st.write("상품명 검색과 카테고리 필터로 원하는 상품을 찾습니다.")

    with cart_column:
        with st.container(border=True):
            st.markdown("### 🛒 장바구니")
            st.write("상품 수량을 조절하고 주문 예정 금액을 확인합니다.")

    with dashboard_column:
        with st.container(border=True):
            st.markdown("### 📊 쇼핑 데이터")
            st.write("상품과 카테고리 현황을 테이블과 차트로 확인합니다.")


def render_login_status() -> None:
    if is_logged_in():
        st.success(f"{get_display_name()}님, 로그인 상태입니다.")
    else:
        st.info("현재 로그아웃 상태입니다. 장바구니 이용 전 로그인해 주세요.")


def render_backend_status() -> None:
    st.subheader("서비스 연결 상태")
    st.caption("백엔드 Mock 서버가 실행된 뒤 연결 상태를 확인할 수 있습니다.")

    if not st.button("연결 상태 확인"):
        return

    try:
        with st.spinner("서버 연결 상태를 확인하는 중입니다..."):
            result = check_health()
    except (ApiConnectionError, ApiResponseError) as exc:
        st.error(str(exc))
    else:
        status = result.get("status", "ok")
        st.success(f"백엔드 서버에 연결되었습니다. 상태: {status}")


def main() -> None:
    initialize_session()
    render_header()
    st.divider()
    render_login_status()
    render_features()
    st.divider()
    render_backend_status()


main()
