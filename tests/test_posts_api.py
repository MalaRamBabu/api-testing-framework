import pytest


class TestPostsAPI:
    """
    Test Suite: Posts API
    Endpoint: https://jsonplaceholder.typicode.com/posts
    """

    # ── GET Tests ─────────────────────────────────────────────────────────────

    def test_get_all_posts_status_200(self, posts_api):
        """TC-001: GET /posts returns 200 OK"""
        response = posts_api.get_all_posts()
        posts_api.assert_status_code(response, 200)

    def test_get_all_posts_returns_list(self, posts_api):
        """TC-002: GET /posts returns a list"""
        response = posts_api.get_all_posts()
        data = response.json()
        assert isinstance(data, list), "Response should be a list"

    def test_get_all_posts_returns_100_posts(self, posts_api):
        """TC-003: GET /posts returns exactly 100 posts"""
        response = posts_api.get_all_posts()
        data = response.json()
        assert len(data) == 100, f"Expected 100 posts, got {len(data)}"

    def test_get_all_posts_response_time(self, posts_api):
        """TC-004: GET /posts responds within 3 seconds"""
        response = posts_api.get_all_posts()
        posts_api.assert_response_time(response, max_seconds=3.0)

    def test_get_post_by_id_status_200(self, posts_api):
        """TC-005: GET /posts/1 returns 200 OK"""
        response = posts_api.get_post_by_id(1)
        posts_api.assert_status_code(response, 200)

    def test_get_post_by_id_has_correct_id(self, posts_api):
        """TC-006: GET /posts/1 returns post with id=1"""
        response = posts_api.get_post_by_id(1)
        data = response.json()
        assert data["id"] == 1, f"Expected id=1, got {data['id']}"

    def test_get_post_by_id_has_required_fields(self, posts_api):
        """TC-007: GET /posts/1 response has all required fields"""
        response = posts_api.get_post_by_id(1)
        data = response.json()
        for field in ["id", "title", "body", "userId"]:
            assert field in data, f"Missing field: {field}"

    def test_get_post_by_id_title_not_empty(self, posts_api):
        """TC-008: GET /posts/1 title is not empty"""
        response = posts_api.get_post_by_id(1)
        data = response.json()
        assert data["title"].strip() != "", "Post title should not be empty"

    def test_get_invalid_post_returns_404(self, posts_api):
        """TC-009: GET /posts/9999 returns 404 Not Found"""
        response = posts_api.get_post_by_id(9999)
        posts_api.assert_status_code(response, 404)

    def test_get_posts_by_user_id(self, posts_api):
        """TC-010: GET /posts?userId=1 returns posts for user 1"""
        response = posts_api.get_posts_by_user(1)
        posts_api.assert_status_code(response, 200)
        data = response.json()
        assert len(data) > 0, "No posts returned for userId=1"
        for post in data:
            assert post["userId"] == 1, f"Post userId mismatch: {post['userId']}"

    @pytest.mark.parametrize("post_id", [1, 5, 10, 50, 100])
    def test_multiple_post_ids_return_200(self, posts_api, post_id):
        """TC-011: GET /posts/{id} returns 200 for valid IDs"""
        response = posts_api.get_post_by_id(post_id)
        posts_api.assert_status_code(response, 200)

    # ── POST Tests ────────────────────────────────────────────────────────────

    def test_create_post_status_201(self, posts_api, new_post_data):
        """TC-012: POST /posts returns 201 Created"""
        response = posts_api.create_post(
            new_post_data["title"],
            new_post_data["body"],
            new_post_data["user_id"]
        )
        posts_api.assert_status_code(response, 201)

    def test_create_post_returns_id(self, posts_api, new_post_data):
        """TC-013: POST /posts response contains new post id"""
        response = posts_api.create_post(
            new_post_data["title"],
            new_post_data["body"],
            new_post_data["user_id"]
        )
        data = response.json()
        assert "id" in data, "Created post should have an id"
        assert data["id"] is not None, "Post id should not be None"

    def test_create_post_title_matches(self, posts_api, new_post_data):
        """TC-014: POST /posts response title matches request"""
        response = posts_api.create_post(
            new_post_data["title"],
            new_post_data["body"],
            new_post_data["user_id"]
        )
        data = response.json()
        assert data["title"] == new_post_data["title"], \
            f"Title mismatch: {data['title']}"

    # ── PUT Tests ─────────────────────────────────────────────────────────────

    def test_update_post_status_200(self, posts_api, updated_post_data):
        """TC-015: PUT /posts/1 returns 200 OK"""
        response = posts_api.update_post(
            1,
            updated_post_data["title"],
            updated_post_data["body"],
            updated_post_data["user_id"]
        )
        posts_api.assert_status_code(response, 200)

    def test_update_post_title_changed(self, posts_api, updated_post_data):
        """TC-016: PUT /posts/1 response contains updated title"""
        response = posts_api.update_post(
            1,
            updated_post_data["title"],
            updated_post_data["body"],
            updated_post_data["user_id"]
        )
        data = response.json()
        assert data["title"] == updated_post_data["title"], \
            "Title not updated correctly"

    # ── PATCH Tests ───────────────────────────────────────────────────────────

    def test_partial_update_post_status_200(self, posts_api):
        """TC-017: PATCH /posts/1 returns 200 OK"""
        response = posts_api.partial_update_post(1, "Patched Title")
        posts_api.assert_status_code(response, 200)

    def test_partial_update_post_title_updated(self, posts_api):
        """TC-018: PATCH /posts/1 title is updated correctly"""
        response = posts_api.partial_update_post(1, "Patched Title")
        data = response.json()
        assert data["title"] == "Patched Title", \
            f"Title not patched: {data['title']}"

    # ── DELETE Tests ──────────────────────────────────────────────────────────

    def test_delete_post_status_200(self, posts_api):
        """TC-019: DELETE /posts/1 returns 200 OK"""
        response = posts_api.delete_post(1)
        posts_api.assert_status_code(response, 200)

    def test_delete_post_returns_empty_body(self, posts_api):
        """TC-020: DELETE /posts/1 returns empty body"""
        response = posts_api.delete_post(1)
        data = response.json()
        assert data == {}, f"Delete should return empty body, got: {data}"
