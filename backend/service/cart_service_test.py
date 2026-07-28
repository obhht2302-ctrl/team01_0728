# backend/service/cart_service.py       by jjye

# app/services/cart_service.py
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

# from app.core.supabase_client import get_supabase
from backend.model.cart import (
    CartCreate, CartListGet, CartPublic, CartUpdate, CartTotalGet
)
from backend.service.product_service import product_get

# DB 대신 사용하는 가상 장바구니 목록
mock_cart_list: list[CartPublic] = []
cart_item_count = 1

def cart_get(customer_id: int) -> list[CartPublic]:
    response_datas : list[CartPublic] = []
    for cart in mock_cart_list :
        if customer_id == cart.user_id:
            response_datas.append(cart)
   
    return response_datas


def cart_add(item: CartCreate) -> CartPublic:
    """장바구니 상품 추가"""
    # global cart_item_count
    cart_item_count = 1
    product = product_get(item.product_id)
    new_cart = CartPublic(
        id = item.id,
        user_id = item.user_id, 
        product_id = product.id,
        price=product.price,
        quantity = item.quantity,
        created_at= datetime.now(ZoneInfo("Asia/Seoul"))
    )

    mock_cart_list.append(new_cart)
    cart_item_count += 1

    return new_cart


def cart_update(cart_id: int, item: CartUpdate) -> CartPublic | None:
    return None


def cart_delete(cart_id: int) -> CartPublic | None:
    response = None
    for item in mock_cart_list :
        if item.id == cart_id:
            mock_cart_list.pop(mock_cart_list.index(item))
            response = item
    return response

# 5. 장바구니 총액만 조회
def cart_get_total_price(customer_id : str) -> CartTotalGet :
    # supabase = get_supabase()
    # getalldata = cart_get(customer_id)
    # # print(getalldata)
    
    # total_price = 0
    # for data in getalldata:
    #     if data['customer_id'] == customer_id:
    #         product = (
    #                 supabase.table("products")
    #                 .select("id, name, price")
    #                 .eq("id", data['product_id'])
    #                 .execute()
    #                 .data
    #             )
    #         # print("product data:", product)
    #         # print("product price : " , product['price'])
    #         price = data['quantity'] * product[0]['price']
            
    #         # print(data["quantity"])
    #         total_price += price

    # return CartTotalGet(total_price=total_price)
    return None