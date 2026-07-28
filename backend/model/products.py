"""상품 데이터를 메모리에서 관리하는 간단한 저장소."""

from datetime import datetime, timezone
from typing import TypedDict


class Product(TypedDict):
    """상품 한 건의 데이터 형식."""

    id: int
    name: str
    description: str
    category: str
    price: int
    stock: int
    image_url: str | None
    created_at: str


# 프로그램을 종료하면 저장된 데이터도 사라지는 교육용 인메모리 저장소입니다.
products: dict[int, Product] = {}
_next_product_id = 1


def create_product(
    name: str,
    description: str,
    category: str,
    price: int,
    stock: int = 0,
    image_url: str | None = None,
) -> Product:
    """새 상품을 저장하고 생성된 상품을 반환합니다."""
    global _next_product_id

    if price < 0:
        raise ValueError("상품 가격은 0 이상이어야 합니다.")
    if stock < 0:
        raise ValueError("상품 재고는 0 이상이어야 합니다.")

    product = Product(
        id=_next_product_id,
        name=name,
        description=description,
        category=category,
        price=price,
        stock=stock,
        image_url=image_url,
        created_at=datetime.now(timezone.utc).isoformat(),
    )
    products[_next_product_id] = product
    _next_product_id += 1
    return product.copy()


def get_product(product_id: int) -> Product | None:
    """ID에 해당하는 상품을 반환합니다."""
    product = products.get(product_id)
    return product.copy() if product else None


def get_products() -> list[Product]:
    """저장된 모든 상품을 ID 순서로 반환합니다."""
    return [products[product_id].copy() for product_id in sorted(products)]


def update_product(product_id: int, **changes: object) -> Product | None:
    """상품의 전달된 필드만 수정합니다."""
    product = products.get(product_id)
    if product is None:
        return None

    editable_fields = {
        "name",
        "description",
        "category",
        "price",
        "stock",
        "image_url",
    }
    unknown_fields = set(changes) - editable_fields
    if unknown_fields:
        fields = ", ".join(sorted(unknown_fields))
        raise ValueError(f"수정할 수 없는 필드입니다: {fields}")

    price = changes.get("price", product["price"])
    stock = changes.get("stock", product["stock"])
    if not isinstance(price, int) or price < 0:
        raise ValueError("상품 가격은 0 이상의 정수여야 합니다.")
    if not isinstance(stock, int) or stock < 0:
        raise ValueError("상품 재고는 0 이상의 정수여야 합니다.")

    product.update(changes)  # type: ignore[typeddict-item]
    return product.copy()


def delete_product(product_id: int) -> bool:
    """상품을 삭제하고 삭제 여부를 반환합니다."""
    return products.pop(product_id, None) is not None
