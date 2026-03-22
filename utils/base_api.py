import requests


class BaseAPI:
    """
    Base class for all API modules.
    Contains common reusable HTTP methods.
    """

    BASE_URL = "https://jsonplaceholder.typicode.com"

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept":       "application/json",
        })

    def get(self, endpoint, params=None):
        """Send GET request"""
        response = self.session.get(
            f"{self.BASE_URL}{endpoint}",
            params=params
        )
        return response

    def post(self, endpoint, body=None):
        """Send POST request"""
        response = self.session.post(
            f"{self.BASE_URL}{endpoint}",
            json=body
        )
        return response

    def put(self, endpoint, body=None):
        """Send PUT request (full update)"""
        response = self.session.put(
            f"{self.BASE_URL}{endpoint}",
            json=body
        )
        return response

    def patch(self, endpoint, body=None):
        """Send PATCH request (partial update)"""
        response = self.session.patch(
            f"{self.BASE_URL}{endpoint}",
            json=body
        )
        return response

    def delete(self, endpoint):
        """Send DELETE request"""
        response = self.session.delete(
            f"{self.BASE_URL}{endpoint}"
        )
        return response

    # ── Common Assertion Helpers ──────────────────────────────────────────────

    def assert_status_code(self, response, expected_code):
        """Assert HTTP status code matches expected"""
        assert response.status_code == expected_code, \
            f"Expected {expected_code}, got {response.status_code}. Body: {response.text}"

    def assert_response_time(self, response, max_seconds=3.0):
        """Assert API response time is within acceptable limit"""
        elapsed = response.elapsed.total_seconds()
        assert elapsed <= max_seconds, \
            f"Response too slow: {elapsed:.2f}s (max {max_seconds}s)"

    def assert_key_in_response(self, response, key):
        """Assert a specific key exists in JSON response"""
        data = response.json()
        assert key in data, f"Key '{key}' not found in response: {data}"

    def assert_not_empty(self, response):
        """Assert response body is not empty"""
        assert response.text.strip() != "", "Response body is empty"
        assert response.json() is not None, "Response JSON is None"
