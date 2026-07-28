"""장바구니 페이지: FastAPI의 /api/carts CRUD와 연결합니다."""

import os

import httpx
import streamlit as st


API_BASE_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")


def auth_headers() -> dict[str, str]:
    """백엔드 담당자 안내: carts의 모든 API 호출에는 JWT Bearer 토큰을 사용합니다."""
    token = st.session_state.get("access_token", "")
    return {"Authorization": f"Bearer {token}"} if token else {}


def get_cart() -> tuple[list[dict], str | None]:
    """백엔드 계약: GET /api/carts -> [{id, quantity, product:{name, price, stock}}]."""
    try:
        response = httpx.get(f"{API_BASE_URL}/api/carts", headers=auth_headers(), timeout=3.0)
        response.raise_for_status()
        payload = response.json()
        return (payload.get("items", payload) if isinstance(payload, dict) else payload), None
    except (httpx.HTTPError, ValueError) as exc:
        return [], str(exc)


def change_quantity(cart_id: int, quantity: int) -> bool:
    """백엔드 계약: PATCH /api/carts/{cart_id} body={quantity}; 성공 시 200/204을 반환합니다."""
    try:
        response = httpx.patch(f"{API_BASE_URL}/api/carts/{cart_id}", json={"quantity": quantity}, headers=auth_headers(), timeout=3.0)
        response.raise_for_status()
        return True
    except httpx.HTTPError:
        return False


def delete_item(cart_id: int) -> bool:
    """백엔드 계약: DELETE /api/carts/{cart_id}; 본인 장바구니 항목만 삭제되도록 서버에서 검증합니다."""
    try:
        response = httpx.delete(f"{API_BASE_URL}/api/carts/{cart_id}", headers=auth_headers(), timeout=3.0)
        response.raise_for_status()
        return True
    except httpx.HTTPError:
        return False


st.set_page_config(page_title="장바구니", page_icon="🛒", layout="wide")
st.title("장바구니")
items, error = get_cart()

if error:
    st.warning("장바구니 정보를 불러오지 못했습니다. 로그인 및 백엔드 연결 상태를 확인하세요.")

if not items:
    st.info("🛒 장바구니가 비어 있습니다. 상품 페이지에서 마음에 드는 상품을 담아 보세요.")
    st.stop()

# 각 행의 product는 백엔드 응답에 중첩되거나 평면 구조일 수 있어 둘 다 허용합니다.
total_quantity = 0
total_price = 0
header = st.columns([4, 1.2, 1.4, 1.4, 0.9])
for col, label in zip(header, ["상품", "가격", "수량", "합계", "관리"]):
    col.markdown(f"**{label}**")
st.divider()

for item in items:
    product = item.get("product", item)
    quantity = int(item.get("quantity", 1))
    price = int(product.get("price", 0))
    stock = int(product.get("stock", quantity))
    subtotal = quantity * price
    total_quantity += quantity
    total_price += subtotal
    cols = st.columns([4, 1.2, 1.4, 1.4, 0.9])
    cols[0].write(product.get("name", "상품명 없음"))
    cols[1].write(f"₩{price:,}")
    new_quantity = cols[2].number_input("수량", 1, max(1, stock), quantity, key=f"qty_{item['id']}", label_visibility="collapsed")
    cols[3].write(f"₩{subtotal:,}")
    if cols[2].button("변경", key=f"update_{item['id']}"):
        if change_quantity(item["id"], new_quantity):
            st.rerun()
        st.error("수량 변경에 실패했습니다.")
    if cols[4].button("삭제", key=f"delete_{item['id']}"):
        if delete_item(item["id"]):
            st.rerun()
        st.error("삭제에 실패했습니다.")

st.divider()
metric1, metric2 = st.columns(2)
metric1.metric("전체 수량", f"{total_quantity:,}개")
metric2.metric("총금액", f"₩{total_price:,}")
