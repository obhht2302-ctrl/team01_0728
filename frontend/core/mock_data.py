from collections import defaultdict
from pathlib import Path
from typing import Any


PRODUCT_IMAGE_DIR = (
    Path(__file__).resolve().parent.parent
    / "assets"
    / "images"
    / "products"
)

SAMPLE_PRODUCTS = [
    {"id": 1, "name": "버건디 스트라이프 롱슬리브", "description": "여유로운 핏의 버건디 스트라이프 긴팔 티셔츠", "category": "상의", "price": 39000, "image_url": str(PRODUCT_IMAGE_DIR / "product_01.jpg")},
    {"id": 2, "name": "블랙 스트라이프 반팔 티셔츠", "description": "가볍게 입기 좋은 블랙 스트라이프 반팔 티셔츠", "category": "상의", "price": 29000, "image_url": str(PRODUCT_IMAGE_DIR / "product_02.jpg")},
    {"id": 3, "name": "워시드 데님 버뮤다 팬츠", "description": "빈티지 워싱이 돋보이는 와이드 데님 버뮤다 팬츠", "category": "하의", "price": 49000, "image_url": str(PRODUCT_IMAGE_DIR / "product_03.jpg")},
    {"id": 4, "name": "리워크 니트 후디", "description": "패치워크 디테일의 유니크한 그레이 후드 스웨트셔츠", "category": "상의", "price": 89000, "image_url": str(PRODUCT_IMAGE_DIR / "product_04.jpg")},
    {"id": 5, "name": "그래픽 스웨트 쇼츠", "description": "밴딩 허리와 그래픽 포인트가 있는 블랙 쇼츠", "category": "하의", "price": 35000, "image_url": str(PRODUCT_IMAGE_DIR / "product_05.jpg")},
    {"id": 6, "name": "사이드 라인 와이드 데님", "description": "사이드 스트라이프가 더해진 라이트 블루 와이드 데님", "category": "하의", "price": 59000, "image_url": str(PRODUCT_IMAGE_DIR / "product_06.jpg")},
    {"id": 7, "name": "스티치 와이드 데님 팬츠", "description": "화이트 스티치 라인이 돋보이는 딥블루 와이드 팬츠", "category": "하의", "price": 62000, "image_url": str(PRODUCT_IMAGE_DIR / "product_07.jpg")},
    {"id": 8, "name": "핀턱 와이드 데님 팬츠", "description": "세로 핀턱 디테일의 클래식 인디고 데님 팬츠", "category": "하의", "price": 64000, "image_url": str(PRODUCT_IMAGE_DIR / "product_08.jpg")},
    {"id": 9, "name": "워시드 오버핏 티셔츠", "description": "빈티지한 워싱 질감의 그레이 오버핏 반팔 티셔츠", "category": "상의", "price": 32000, "image_url": str(PRODUCT_IMAGE_DIR / "product_09.jpg")},
    {"id": 10, "name": "에센셜 집업 후디", "description": "데일리로 활용하기 좋은 라이트 그레이 집업 후디", "category": "상의", "price": 69000, "image_url": str(PRODUCT_IMAGE_DIR / "product_10.jpg")},
]


def get_sample_product(product_id: int) -> dict[str, Any] | None:
    return next(
        (product for product in SAMPLE_PRODUCTS if product["id"] == product_id),
        None,
    )


def build_sample_dashboard() -> dict[str, Any]:
    category_prices: dict[str, list[int]] = defaultdict(list)
    for product in SAMPLE_PRODUCTS:
        category_prices[product["category"]].append(product["price"])

    category_counts = {
        category: len(prices)
        for category, prices in category_prices.items()
    }
    average_prices = {
        category: sum(prices) // len(prices)
        for category, prices in category_prices.items()
    }

    return {
        "metrics": {
            "product_count": len(SAMPLE_PRODUCTS),
            "category_count": len(category_counts),
        },
        "products": SAMPLE_PRODUCTS,
        "category_counts": category_counts,
        "average_prices": average_prices,
    }
