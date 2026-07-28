"""상품 목록 페이지: FastAPI의 GET /api/products, POST /api/carts와 연결합니다."""

import os
from pathlib import Path

import httpx
import streamlit as st


# 백엔드 담당자 안내: 실행 환경에서는 BACKEND_URL에 FastAPI 주소를 설정합니다.
# 예) BACKEND_URL=http://127.0.0.1:8000
API_BASE_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")

# 백엔드 미연동 중에도 프론트 UI를 확인할 수 있는 임시 표시용 데이터입니다.
SAMPLE_PRODUCTS = [
    {"id": 1, "name": "무선 블루투스 이어폰", "description": "선명한 사운드와 편안한 착용감", "category": "디지털", "price": 59000, "stock": 18, "image_url": ""},
    {"id": 2, "name": "데일리 텀블러", "description": "보온·보냉이 가능한 600ml 텀블러", "category": "리빙", "price": 22000, "stock": 7, "image_url": ""},
    {"id": 3, "name": "코튼 오버핏 셔츠", "description": "가볍게 입기 좋은 베이직 셔츠", "category": "패션", "price": 39000, "stock": 0, "image_url": ""},
]

# 로컬 미리보기에서도 실제 상품 사진을 표시할 수 있도록 프로젝트 내 사진 폴더를 사용합니다.
PRODUCT_IMAGE_DIR = Path(__file__).resolve().parent.parent / "images"
SAMPLE_PRODUCTS = [
    {"id": 1, "name": "버건디 스트라이프 롱슬리브", "description": "여유로운 핏의 버건디 스트라이프 긴팔 티셔츠", "category": "패션", "price": 39000, "stock": 18, "image_url": str(PRODUCT_IMAGE_DIR / "product_01.jpg")},
    {"id": 2, "name": "블랙 스트라이프 반팔 티셔츠", "description": "가볍게 입기 좋은 블랙 스트라이프 반팔 티셔츠", "category": "패션", "price": 29000, "stock": 12, "image_url": str(PRODUCT_IMAGE_DIR / "product_02.jpg")},
    {"id": 3, "name": "워시드 데님 버뮤다 팬츠", "description": "빈티지 워싱이 돋보이는 와이드 데님 버뮤다 팬츠", "category": "패션", "price": 49000, "stock": 8, "image_url": str(PRODUCT_IMAGE_DIR / "product_03.jpg")},
    {"id": 4, "name": "리워크 니트 후디", "description": "패치워크 디테일의 유니크한 그레이 후드 스웨트셔츠", "category": "패션", "price": 89000, "stock": 4, "image_url": str(PRODUCT_IMAGE_DIR / "product_04.jpg")},
    {"id": 5, "name": "그래픽 스웨트 쇼츠", "description": "밴딩 허리와 그래픽 포인트가 있는 블랙 쇼츠", "category": "패션", "price": 35000, "stock": 15, "image_url": str(PRODUCT_IMAGE_DIR / "product_05.jpg")},
    {"id": 6, "name": "사이드 라인 와이드 데님", "description": "사이드 스트라이프가 더해진 라이트 블루 와이드 데님", "category": "패션", "price": 59000, "stock": 6, "image_url": str(PRODUCT_IMAGE_DIR / "product_06.jpg")},
    {"id": 7, "name": "스티치 와이드 데님 팬츠", "description": "화이트 스티치 라인이 돋보이는 딥블루 와이드 팬츠", "category": "패션", "price": 62000, "stock": 9, "image_url": str(PRODUCT_IMAGE_DIR / "product_07.jpg")},
    {"id": 8, "name": "핀턱 와이드 데님 팬츠", "description": "세로 핀턱 디테일의 클래식 인디고 데님 팬츠", "category": "패션", "price": 64000, "stock": 5, "image_url": str(PRODUCT_IMAGE_DIR / "product_08.jpg")},
    {"id": 9, "name": "워시드 오버핏 티셔츠", "description": "빈티지한 워싱 질감의 그레이 오버핏 반팔 티셔츠", "category": "패션", "price": 32000, "stock": 20, "image_url": str(PRODUCT_IMAGE_DIR / "product_09.jpg")},
    {"id": 10, "name": "에센셜 집업 후디", "description": "데일리로 활용하기 좋은 라이트 그레이 집업 후디", "category": "패션", "price": 69000, "stock": 11, "image_url": str(PRODUCT_IMAGE_DIR / "product_10.jpg")},
]


def auth_headers() -> dict[str, str]:
    """백엔드 인증 API가 JWT를 요구하므로 session_state의 토큰을 전달합니다."""
    token = st.session_state.get("access_token", "")
    return {"Authorization": f"Bearer {token}"} if token else {}


def fetch_products(params: dict[str, str]) -> tuple[list[dict], str | None]:
    """백엔드 계약: GET /api/products?search=&category=&sort= -> 상품 배열 또는 {items: 배열}."""
    try:
        response = httpx.get(f"{API_BASE_URL}/api/products", params=params, timeout=3.0)
        response.raise_for_status()
        payload = response.json()
        return (payload.get("items", payload) if isinstance(payload, dict) else payload), None
    except (httpx.HTTPError, ValueError) as exc:
        return SAMPLE_PRODUCTS, str(exc)


def add_to_cart(product_id: int, quantity: int) -> tuple[bool, str]:
    """백엔드 계약: POST /api/carts body={product_id, quantity}; 로그인 토큰이 필요합니다."""
    try:
        response = httpx.post(
            f"{API_BASE_URL}/api/carts",
            json={"product_id": product_id, "quantity": quantity},
            headers=auth_headers(),
            timeout=3.0,
        )
        response.raise_for_status()
        return True, "장바구니에 담았습니다."
    except httpx.HTTPStatusError as exc:
        return False, f"장바구니 추가에 실패했습니다. ({exc.response.status_code})"
    except httpx.HTTPError:
        return False, "백엔드 서버에 연결할 수 없습니다."


st.set_page_config(page_title="상품", page_icon="🛍️", layout="wide")
st.title("상품 둘러보기")
st.caption("원하는 상품을 검색하고 장바구니에 담아 보세요.")

search_col, category_col, sort_col = st.columns([2.2, 1, 1])
with search_col:
    search = st.text_input("상품 검색", placeholder="상품명을 입력하세요")
with category_col:
    # 카테고리 목록은 현재 상품 응답에서 추출하며, 추후 GET /api/categories로 교체할 수 있습니다.
    category = st.selectbox("카테고리", ["전체", "디지털", "리빙", "패션"])
with sort_col:
    sort_label = st.selectbox("정렬", ["최신순", "낮은 가격순", "높은 가격순", "이름순"])

sort_map = {"최신순": "latest", "낮은 가격순": "price_asc", "높은 가격순": "price_desc", "이름순": "name"}
products, api_error = fetch_products({"search": search, "category": "" if category == "전체" else category, "sort": sort_map[sort_label]})
if api_error:
    st.info("백엔드 연결 전 미리보기 데이터를 표시 중입니다.")

# API가 필터를 처리하는 것이 원칙이지만, 미리보기 데이터에서도 선택 UI가 동작하도록 보조 필터를 적용합니다.
if api_error:
    products = [p for p in products if search.lower() in p["name"].lower() and (category == "전체" or p["category"] == category)]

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
                stock = int(product.get("stock", 0))
                st.caption(f"재고 {stock:,}개" if stock else "품절")
                quantity = st.number_input("수량", min_value=1, max_value=max(1, stock), value=1, disabled=stock == 0, key=f"quantity_{product['id']}")
                if st.button("장바구니 담기", key=f"cart_{product['id']}", disabled=stock == 0, use_container_width=True):
                    ok, message = add_to_cart(product["id"], quantity)
                    (st.success if ok else st.error)(message)
