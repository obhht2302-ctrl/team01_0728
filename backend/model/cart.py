# backend/model/cart.py         by jjye

from datetime import datetime

from pydantic import BaseModel, Field

# POST /cart/items
# 장바구니에 상품 추가
class CartCreate(BaseModel):
    id: int = Field(default=1, ge=1)
    user_id : int = Field(default=1, ge=1)
    product_id: int = Field(default=1, ge=1)
    quantity: int = Field(default=1, ge=1)
    # created_at : datetime

# PUT /cart/items/{cart_item_id}
# 장바구니 상품 수량 변경
class CartUpdate(BaseModel):
    quantity: int = Field(default=1, ge=1)
    updated_at : datetime

# 장바구니 상품 한 건 조회 응답
class CartPublic(BaseModel):
    id: int
    user_id: int
    product_id: int
    price: int = Field(default=0, ge=0)
    quantity: int = Field(default=1, ge=1)
    created_at : datetime    


# GET /cart
# 목록과 총액을 함께 응답
class CartListGet(BaseModel):
    cart_list: list[CartPublic]
    total_price: int = Field(default=0, ge=0)

# GET /cart/total
# 총액만 응답
class CartTotalGet(BaseModel):
    total_price: int