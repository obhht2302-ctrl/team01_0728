from zoneinfo import ZoneInfo

from backend.model.product import ProductCreate, ProductPublic, ProductUpdate
from datetime import datetime

now = datetime.now(ZoneInfo("Asia/Seoul"))

mock_products: list[ProductPublic] = [
    ProductPublic(
        id=1,
        name="줄무늬 티셔츠",
        description="봄 가을에 입기 편한 티셔츠",
        category="상의",
        price=20000,
        image_url="product_01.jpg",
        created_at=now,
    ),
    ProductPublic(
        id=2,
        name="반팔 라운드 티",
        description="검정 빨강의 라운드 반팔 티",
        category="상의",
        price=10000,
        image_url="product_02.jpg",
        created_at=now,
    ),
    ProductPublic(
        id=3,
        name="5부 반바지",
        description="연청의 5부 반바지",
        category="하의",
        price=65000,
        image_url="product_03.jpg",
        created_at=now,
    ),
    ProductPublic(
        id=4,
        name="회색 후드티",
        description="회색 박시한 나이키 브랜드 후드티",
        category="상의",
        price=35000,
        image_url="product_04.jpg",
        created_at=now,
    ),
    ProductPublic(
        id=5,
        name="검정 츄리닝",
        description="검정 츄리닝 바지 ",
        category="하의",
        price=25000,
        image_url="product_05.jpg",
        created_at=now,
    ),
]

# 3. 한개조회
def product_get(product_id:int) -> ProductPublic:
    print("한개 조회 실행")
    for data in mock_products:
        if product_id == data.id:
            response = ProductPublic(
                id=data.id,
                category= data.category,
                name= data.name,
                description=data.description,
                price= data.price,
                created_at=data.created_at,
                image_url=data.image_url
            )

    return response