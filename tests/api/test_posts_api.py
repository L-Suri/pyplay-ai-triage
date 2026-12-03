import pytest
import requests


@pytest.mark.api
@pytest.mark.smoke
@pytest.mark.parametrize("post_id,expected_user_id", [(1, 1), (2, 1), (11, 2)])
def test_get_single_post_schema_and_values(api_client, post_id, expected_user_id):
    response = api_client.get(f"/posts/{post_id}")
    data = response.json()

    assert response.status_code == 200
    assert data["id"] == post_id
    assert data["userId"] == expected_user_id
    assert isinstance(data["title"], str) and len(data["title"]) > 0
    assert isinstance(data["body"], str) and len(data["body"]) > 0


@pytest.mark.api
def test_filter_posts_by_user_id(api_client):
    response = api_client.get("/posts", params={"userId": 1})
    posts = response.json()

    assert response.status_code == 200
    assert isinstance(posts, list) and len(posts) > 0
    assert all(post["userId"] == 1 for post in posts)


@pytest.mark.api
def test_create_post_returns_created_resource(api_client):
    payload = {
        "title": "QA Automation Post",
        "body": "Validating POST request schema and status code",
        "userId": 1,
    }
    response = api_client.post("/posts", json=payload)
    data = response.json()

    assert response.status_code == 201
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]
    assert isinstance(data["id"], int)


@pytest.mark.api
@pytest.mark.negative
@pytest.mark.parametrize("invalid_post_id", [0, 99999])
def test_get_nonexistent_post_raises_http_error(api_client, invalid_post_id):
    with pytest.raises(requests.HTTPError) as exc_info:
        api_client.get(f"/posts/{invalid_post_id}")

    assert exc_info.value.response is not None
    assert exc_info.value.response.status_code == 404


@pytest.mark.api
@pytest.mark.negative
def test_post_to_invalid_endpoint_raises_http_error(api_client):
    with pytest.raises(requests.HTTPError) as exc_info:
        api_client.post("/invalid-endpoint-check", json={"title": "Invalid"})

    assert exc_info.value.response is not None
    assert exc_info.value.response.status_code == 404
