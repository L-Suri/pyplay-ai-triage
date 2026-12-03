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