"""관리 대시보드: FastAPI의 GET /api/dashboard/summary와 연결합니다."""

import httpx
import pandas as pd
import streamlit as st

from core.config import API_BASE_URL, API_TIMEOUT, USE_MOCK_DATA
from core.mock_data import build_sample_dashboard


def auth_headers() -> dict[str, str]:
    """대시보드가 인증 대상이면 기존 로그인 토큰을 Authorization 헤더로 전달합니다."""
    token = st.session_state.get("access_token", "")
    return {"Authorization": f"Bearer {token}"} if token else {}


def fetch_summary() -> tuple[dict | None, str | None]:
    """백엔드 계약: GET /api/dashboard/summary -> metrics, products, category_counts, average_prices."""
    if USE_MOCK_DATA:
        return build_sample_dashboard(), None

    try:
        response = httpx.get(
            f"{API_BASE_URL}/api/dashboard/summary",
            headers=auth_headers(),
            timeout=API_TIMEOUT,
        )
        response.raise_for_status()
        return response.json(), None
    except (httpx.HTTPError, ValueError) as exc:
        return None, str(exc)


st.title("상품 현황 대시보드")
summary, error = fetch_summary()

if error:
    st.warning("대시보드 데이터를 불러오지 못했습니다. 백엔드 API 연결 후 지표와 차트가 표시됩니다.")
    st.stop()

# 백엔드 담당자 안내: metrics 키는 product_count, category_count를 권장합니다.
metrics = summary.get("metrics", summary)
metric_columns = st.columns(2)
metric_columns[0].metric("상품 수", f"{int(metrics.get('product_count', 0)):,}개")
metric_columns[1].metric("카테고리 수", f"{int(metrics.get('category_count', 0)):,}개")

st.subheader("상품 데이터")
# products는 [{id, name, category, price}] 형식의 목록을 기대합니다.
products_df = pd.DataFrame(summary.get("products", []))
if products_df.empty:
    st.info("표시할 상품 데이터가 없습니다.")
else:
    st.dataframe(products_df, use_container_width=True, hide_index=True)

left, right = st.columns(2)
with left:
    st.subheader("카테고리별 상품 수")
    # category_counts: [{category: "디지털", count: 3}] 또는 {"디지털": 3} 모두 허용합니다.
    category_counts = summary.get("category_counts", {})
    counts_df = pd.DataFrame(category_counts.items(), columns=["category", "count"]) if isinstance(category_counts, dict) else pd.DataFrame(category_counts)
    if not counts_df.empty:
        st.bar_chart(counts_df.set_index("category")["count"])
    else:
        st.info("카테고리 집계 데이터가 없습니다.")
with right:
    st.subheader("카테고리별 평균 가격")
    # average_prices: [{category: "디지털", average_price: 50000}] 또는 딕셔너리 형식을 허용합니다.
    average_prices = summary.get("average_prices", {})
    prices_df = pd.DataFrame(average_prices.items(), columns=["category", "average_price"]) if isinstance(average_prices, dict) else pd.DataFrame(average_prices)
    if not prices_df.empty:
        st.bar_chart(prices_df.set_index("category")["average_price"])
    else:
        st.info("평균 가격 데이터가 없습니다.")
