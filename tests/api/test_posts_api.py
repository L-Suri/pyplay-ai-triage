from utils.config import settings
from utils.api_client import ApiClient

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_single_post_schema_and_values():
    client = ApiClient(BASE_URL)
    response = client.get("/posts/1")

    assert response.status_code == 200
    assert "application/json" in response.headers.get("Content-Type", "")

    data = response.json()
    expected_keys = {"userId", "id", "title", "body"}
    assert expected_keys.issubset(data.keys())
    assert data["id"] == 1
    assert isinstance(data["title"], str) and len(data["title"].strip()) > 0


def test_filter_posts_by_user_id():
    client = ApiClient(BASE_URL)
    response = client.get("/posts", params={"userId": 1})

    assert response.status_code == 200
    posts = response.json()
    assert len(posts) > 0
    assert all(post["userId"] == 1 for post in posts)

def test_create_post_returns_created_resource():
    client = ApiClient(settings.api_base_url, timeout=settings.request_timeout)
    payload = {
        "title": "QA Automation Post",
        "body": "Validating POST request schema and status code",
        "userId": 1,
    }
    response = client.post("/posts", json=payload)

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]
    assert isinstance(data["id"], int)

