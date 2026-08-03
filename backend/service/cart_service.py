# backend/service/cart_service.py       by jjye

# app/services/cart_service.py
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

# from app.core.supabase_client import get_supabase
from backend.model.cart import (
    CartCreate, CartListGet, CartPublic, CartUpdate, CartTotalGet
)


def cart_get(customer_id: str) -> CartListGet:
    supabase = get_supabase()

    cart_response = (
        supabase.table("carts")
        .select("*")
        .eq("customer_id", customer_id)
        .execute()
    )

    print(cart_response.data)
    
    if not cart_response.data :
        return None

    return cart_response.data
    # return CartListGet.model_validate(cart_response.data[0])


def cart_add(item: CartCreate) -> CartPublic:
    """장바구니 상품 추가"""
    supabase = get_supabase()

    #product_id를 가져오기위한..
    product = (
        supabase.table("products")
        .select("id")
        .eq("id", item.product_id)
        .execute()
        .data
    )
    if not product:
        return None

    existing = (
        supabase.table("carts")
        .select("*")
        .eq("customer_id", item.user_id)
        .eq("product_id", item.product_id)
        .execute()
        .data
    )

    # 이미 같은 상품이 있다면 수량 누적
    if existing:
        cart = existing[0]
        return (
            supabase.table("carts")
            .update({"quantity": cart["quantity"] + item.quantity})
            .eq("id", cart["id"])
            .execute()
            .data[0]
        )
    result = (
        supabase.table("carts")
        .insert(
            {
                "id": f"cart_{datetime.now(ZoneInfo("Asia/Seoul")).strftime("%Y%m%d%H%M%S%f")}",
                "customer_id": item.user_id,
                "product_id": item.product_id,
                "quantity": item.quantity,
                "created_at": datetime.now(ZoneInfo("Asia/Seoul")).isoformat(),
            }
        )
        .execute()
    )
    return result.data[0]


def cart_update(cart_id: str, item: CartUpdate) -> CartPublic | None:
    supabase = get_supabase()

    result = (
        supabase.table("carts")
        .update({"quantity": item.quantity})
        .eq("id", cart_id)
        .execute()
        .data
    )
    return result[0] if result else None


def cart_delete(cart_id: str) -> CartPublic | None:
    supabase = get_supabase()

    result = (
        supabase.table("carts")
        .delete()
        .eq("id", cart_id)
        .execute()
        .data
    )
    return result[0] if result else None

# 5. 장바구니 총액만 조회
def cart_get_total_price(customer_id : str) -> CartTotalGet :
    supabase = get_supabase()
    getalldata = cart_get(customer_id)
    # print(getalldata)
    
    total_price = 0
    for data in getalldata:
        if data['customer_id'] == customer_id:
            product = (
                    supabase.table("products")
                    .select("id, name, price")
                    .eq("id", data['product_id'])
                    .execute()
                    .data
                )
            # print("product data:", product)
            # print("product price : " , product['price'])
            price = data['quantity'] * product[0]['price']
            
            # print(data["quantity"])
            total_price += price

    return CartTotalGet(total_price=total_price)