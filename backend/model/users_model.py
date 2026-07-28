from typing import TypedDict
from pydantic import BaseModel


class UserCreate(BaseModel):
    """회원 생성 요청 데이터."""

    email: str
    username: str
    password: str
    is_active: bool = True


class LoginRequest(BaseModel):
    """로그인 요청 데이터."""

    login_id: str
    password: str


class User(TypedDict):
    id: int
    email: str
    username: str
    password: str
    is_active: bool
    created_at: str


users: dict[int, User] = {}
