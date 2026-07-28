from fastapi import APIRouter
from backend.model.product import * 
from backend.service.product_service import *

product_router = APIRouter()

# # 1. create
# @product_router.post("/product/create")
# def create(product:ProductCreate) -> ProductGet:
#     """  """
#     return product_create(product)

# 2. 한개 조회
@product_router.get("/product/get/{product_id}")
def get(product_id:int) -> ProductPublic:
    return product_get(product_id)