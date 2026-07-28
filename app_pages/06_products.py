"""상품 목록 페이지: FastAPI의 GET /api/products, POST /api/carts와 연결합니다."""

import httpx
import streamlit as st

from core.auth import is_logged_in
from core.config import API_BASE_URL, API_TIMEOUT, USE_MOCK_DATA
from core.mock_data import SAMPLE_PRODUCTS


def auth_headers() -> dict[str, str]:
    """백엔드 인증 API가 JWT를 요구하므로 session_state의 토큰을 전달합니다."""
    token = st.session_state.get("access_token", "")
    return {"Authorization": f"Bearer {token}"} if token else {}


def fetch_products(params: dict[str, str]) -> tuple[list[dict], str | None]:
    """백엔드 계약: GET /api/products?search=&category=&sort= -> 상품 배열 또는 {items: 배열}."""
    if USE_MOCK_DATA:
        return SAMPLE_PRODUCTS, "mock-mode"

    try:
        response = httpx.get(
            f"{API_BASE_URL}/api/products",
            params=params,
            timeout=API_TIMEOUT,
        )
        response.raise_for_status()
        payload = response.json()
        return (payload.get("items", payload) if isinstance(payload, dict) else payload), None
    except (httpx.HTTPError, ValueError) as exc:
        return SAMPLE_PRODUCTS, str(exc)


def add_to_cart(product_id: int, quantity: int) -> tuple[bool, str]:
    """백엔드 계약: POST /api/carts body={product_id, quantity}; 로그인 토큰이 필요합니다."""
    if USE_MOCK_DATA:
        cart = st.session_state.setdefault("mock_cart", {})
        cart[product_id] = cart.get(product_id, 0) + quantity
        return True, "장바구니에 담았습니다."

    try:
        response = httpx.post(
            f"{API_BASE_URL}/api/carts",
            json={"product_id": product_id, "quantity": quantity},
            headers=auth_headers(),
            timeout=API_TIMEOUT,
        )
        response.raise_for_status()
        return True, "장바구니에 담았습니다."
    except httpx.HTTPStatusError as exc:
        return False, f"장바구니 추가에 실패했습니다. ({exc.response.status_code})"
    except httpx.HTTPError:
        return False, "백엔드 서버에 연결할 수 없습니다."


st.title("상품 둘러보기")
st.caption("원하는 상품을 검색하고 장바구니에 담아 보세요.")

search_col, category_col, sort_col = st.columns([2.2, 1, 1])
with search_col:
    search = st.text_input("상품 검색", placeholder="상품명을 입력하세요")
with category_col:
    # 카테고리 목록은 현재 상품 응답에서 추출하며, 추후 GET /api/categories로 교체할 수 있습니다.
    category = st.selectbox("카테고리", ["전체", "상의", "하의"])
with sort_col:
    sort_label = st.selectbox("정렬", ["낮은 가격순", "높은 가격순"])

sort_map = {"낮은 가격순": "price_asc", "높은 가격순": "price_desc"}
products, api_error = fetch_products({"search": search, "category": "" if category == "전체" else category, "sort": sort_map[sort_label]})
if api_error:
    st.info("백엔드 연결 전 미리보기 데이터를 표시 중입니다.")

# API가 필터를 처리하는 것이 원칙이지만, 미리보기 데이터에서도 선택 UI가 동작하도록 보조 필터를 적용합니다.
if api_error:
    products = [p for p in products if search.lower() in p["name"].lower() and (category == "전체" or p["category"] == category)]

# 백엔드의 정렬 지원 여부와 관계없이 화면에 표시하기 전에 가격순을 보장합니다.
products = sorted(
    products,
    key=lambda product: int(product.get("price", 0)),
    reverse=sort_label == "높은 가격순",
)

if not products:
    st.empty().info("조건에 맞는 상품이 없습니다.")

for start in range(0, len(products), 3):
    for column, product in zip(st.columns(3), products[start : start + 3]):
        with column:
            with st.container(border=True):
                if product.get("image_url"):
                    st.image(product["image_url"], use_container_width=True)
                else:
                    st.markdown("### 🛍️")
                st.caption(product.get("category", "미분류"))
                st.subheader(product.get("name", "상품명 없음"))
                st.write(product.get("description", "상품 설명이 없습니다."))
                st.markdown(f"**₩{int(product.get('price', 0)):,}**")
                quantity = st.number_input(
                    "수량",
                    min_value=1,
                    value=1,
                    key=f"quantity_{product['id']}",
                )
                if st.button("장바구니 담기", key=f"cart_{product['id']}", use_container_width=True):
                    if not is_logged_in():
                        st.warning("장바구니를 이용하려면 먼저 로그인해 주세요.")
                    else:
                        ok, message = add_to_cart(product["id"], quantity)
                        (st.success if ok else st.error)(message)
