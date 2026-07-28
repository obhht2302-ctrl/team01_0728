from fastapi import FastAPI

from backend.router.login_router import router as login_router
from backend.router.users_router import router as user_router


app = FastAPI(title="Mini Project API")
app.include_router(login_router, prefix="/auth", tags=["auth"])
app.include_router(user_router, prefix="/users", tags=["users"])
