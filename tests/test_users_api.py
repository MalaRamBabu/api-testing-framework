import pytest


class TestUsersAPI:
    """
    Test Suite: Users API
    Endpoint: https://jsonplaceholder.typicode.com/users
    """

    def test_get_all_users_status_200(self, users_api):
        """TC-021: GET /users returns 200 OK"""
        response = users_api.get_all_users()
        users_api.assert_status_code(response, 200)

    def test_get_all_users_returns_10_users(self, users_api):
        """TC-022: GET /users returns exactly 10 users"""
        response = users_api.get_all_users()
        data = response.json()
        assert len(data) == 10, f"Expected 10 users, got {len(data)}"

    def test_get_all_users_response_time(self, users_api):
        """TC-023: GET /users responds within 3 seconds"""
        response = users_api.get_all_users()
        users_api.assert_response_time(response, max_seconds=3.0)

    def test_get_user_by_id_status_200(self, users_api):
        """TC-024: GET /users/1 returns 200 OK"""
        response = users_api.get_user_by_id(1)
        users_api.assert_status_code(response, 200)

    def test_get_user_by_id_has_required_fields(self, users_api):
        """TC-025: GET /users/1 has all required fields"""
        response = users_api.get_user_by_id(1)
        data = response.json()
        for field in ["id", "name", "username", "email"]:
            assert field in data, f"Missing field: {field}"

    def test_get_user_email_contains_at_symbol(self, users_api):
        """TC-026: GET /users/1 email is valid format"""
        response = users_api.get_user_by_id(1)
        data = response.json()
        assert "@" in data["email"], f"Invalid email: {data['email']}"

    def test_get_invalid_user_returns_404(self, users_api):
        """TC-027: GET /users/9999 returns 404 Not Found"""
        response = users_api.get_user_by_id(9999)
        users_api.assert_status_code(response, 404)

    def test_get_user_posts_status_200(self, users_api):
        """TC-028: GET /users/1/posts returns 200 OK"""
        response = users_api.get_user_posts(1)
        users_api.assert_status_code(response, 200)

    def test_get_user_posts_not_empty(self, users_api):
        """TC-029: GET /users/1/posts returns at least one post"""
        response = users_api.get_user_posts(1)
        data = response.json()
        assert len(data) > 0, "User should have at least one post"

    def test_get_user_todos_status_200(self, users_api):
        """TC-030: GET /users/1/todos returns 200 OK"""
        response = users_api.get_user_todos(1)
        users_api.assert_status_code(response, 200)

    def test_create_user_status_201(self, users_api, new_user_data):
        """TC-031: POST /users returns 201 Created"""
        response = users_api.create_user(
            new_user_data["name"],
            new_user_data["username"],
            new_user_data["email"]
        )
        users_api.assert_status_code(response, 201)

    def test_create_user_name_matches(self, users_api, new_user_data):
        """TC-032: POST /users response name matches request"""
        response = users_api.create_user(
            new_user_data["name"],
            new_user_data["username"],
            new_user_data["email"]
        )
        data = response.json()
        assert data["name"] == new_user_data["name"], \
            f"Name mismatch: {data['name']}"

    @pytest.mark.parametrize("user_id", [1, 2, 3, 5, 10])
    def test_multiple_user_ids_return_200(self, users_api, user_id):
        """TC-033: GET /users/{id} returns 200 for valid IDs"""
        response = users_api.get_user_by_id(user_id)
        users_api.assert_status_code(response, 200)
