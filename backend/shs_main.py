from fastapi import FastAPI
from backend.router.users_router import router as user_router
app = FastAPI(title="Mini Project API")
app.include_router(user_router, prefix="/users", tags=["users"])
