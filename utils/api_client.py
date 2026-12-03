import requests


class ApiClient:
    """Lightweight REST API client wrapper around requests."""

    def __init__(self, base_url: str, timeout: int = 10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()

    def get(self, endpoint: str, params: dict | None = None) -> requests.Response:
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self.session.get(url, params=params, timeout=self.timeout)
        response.raise_for_status()
        return response

    def post(
        self,
        endpoint: str,
        json: dict | list | None = None,
        data: dict | str | None = None,
    ) -> requests.Response:
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self.session.post(url, json=json, data=data, timeout=self.timeout)
        response.raise_for_status()
        return response
