import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    api_base_url: str = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com").rstrip("/")
    ui_base_url: str = os.getenv("UI_BASE_URL", "https://example.com").rstrip("/")
    request_timeout: float = float(os.getenv("REQUEST_TIMEOUT", "10"))


settings = Settings()
