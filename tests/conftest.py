import pytest
from utils.api_client import ApiClient
from utils.config import settings


@pytest.fixture
def api_client() -> ApiClient:
    return ApiClient(base_url=settings.api_base_url, timeout=settings.request_timeout)
