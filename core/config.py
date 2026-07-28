import os
from pathlib import Path

from dotenv import load_dotenv


FRONTEND_DIR = Path(__file__).resolve().parent.parent
load_dotenv(FRONTEND_DIR / ".env")

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000").rstrip("/")
API_TIMEOUT = float(os.getenv("API_TIMEOUT", "10"))

# 상품/장바구니/대시보드 API가 아직 준비되지 않은 개발 환경에서는
# 로컬 샘플 데이터로 페이지를 실행합니다. 실제 API를 사용할 때는
# 환경변수 USE_MOCK_DATA=false를 설정하세요.
USE_MOCK_DATA = os.getenv("USE_MOCK_DATA", "true").strip().lower() in {
    "1",
    "true",
    "yes",
    "on",
}

# TODO(BACKEND): 백엔드 명세가 나오면 이 경로만 최종 확인합니다.
HEALTH_ENDPOINT = "/health"
LOGIN_ENDPOINT = "/api/auth/login"
