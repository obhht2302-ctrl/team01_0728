# backend/routers/cart.py         by jjye
from fastapi import APIRouter, HTTPException

from backend.core.config import ApiResponse
from backend.model.cart import CartCreate, CartUpdate
from backend.service.cart_service_test import (
    cart_add, cart_delete, cart_get, cart_update, cart_get_total_price
    )


cart_router = APIRouter(prefix="/cart", tags=["Cart"])

@cart_router.post("/add")
def add_to_cart(item: CartCreate) -> ApiResponse:
    """상품 장바구니 담기"""
    cart = cart_add(item)

    if cart is None:
        raise HTTPException(status_code=404, detail="상품을 찾을 수 없습니다.")

    return ApiResponse(message="장바구니에 상품을 추가했습니다.", data=cart)


@cart_router.get("/get/{cart_id}")
def get_cart(cart_id: int) -> ApiResponse:
    """장바구니 조회"""
    return ApiResponse(
        message="장바구니를 조회했습니다.",
        data=cart_get(cart_id),
    )

@cart_router.patch("/update/{cart_id}")
def update_cart(cart_id: int, item: CartUpdate) -> ApiResponse:
    """장바구니 상품 수량 수정"""
    cart = cart_update(cart_id, item)

    if cart is None:
        raise HTTPException(status_code=404, detail="장바구니 항목을 찾을 수 없습니다.")

    return ApiResponse(message="장바구니 수량을 변경했습니다.", data=cart)


@cart_router.delete("/delete/{cart_id}")
def delete_cart(cart_id: int) -> ApiResponse:
    """장바구니 상품 삭제"""
    cart = cart_delete(cart_id)

    if cart is None:
        raise HTTPException(status_code=404, detail="장바구니 항목을 찾을 수 없습니다.")

    return ApiResponse(message="장바구니 상품을 삭제했습니다.", data=cart)

@cart_router.get("/cart/total/price/{customer_id}")
def get_total_price_cart(customer_id : int) -> ApiResponse:
    """ 장바구니에 담겨진 상품의 총액만 조회"""
    return ApiResponse(
            message="장바구니의 총 금액입니다.",
            data=cart_get_total_price(customer_id),
        )
