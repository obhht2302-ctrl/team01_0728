from pydantic import BaseModel, Field
from datetime import datetime

class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=50, examples=["바지"])
    price: int = Field(ge=1, examples=[10000])

class ProductUpdate(BaseModel):
    name: str = Field(min_length=1, max_length=50, examples=["청바지"])
    price: int = Field(ge=1, examples=[20000])

class ProductPublic(BaseModel):
    id: int 
    name: str
    description : str
    category : str
    price: int
    image_url : str
    created_at: datetime
