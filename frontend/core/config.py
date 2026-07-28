import os
from pathlib import Path

from dotenv import load_dotenv


FRONTEND_DIR = Path(__file__).resolve().parent.parent
load_dotenv(FRONTEND_DIR / ".env")

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000").rstrip("/")
API_TIMEOUT = float(os.getenv("API_TIMEOUT", "10"))
USE_MOCK_AUTH = os.getenv("USE_MOCK_AUTH", "true").lower() in {
    "1",
    "true",
    "yes",
    "on",
}
USE_MOCK_DATA = os.getenv("USE_MOCK_DATA", "true").lower() in {
    "1",
    "true",
    "yes",
    "on",
}
MOCK_LOGIN_ID = os.getenv("MOCK_LOGIN_ID", "demo")
MOCK_PASSWORD = os.getenv("MOCK_PASSWORD", "demo1234")

# TODO(BACKEND): 백엔드 명세가 나오면 이 경로만 최종 확인합니다.
HEALTH_ENDPOINT = "/health"
LOGIN_ENDPOINT = "/api/auth/login"
