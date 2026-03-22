import pytest


class TestCommentsAPI:
    """
    Test Suite: Comments API
    Endpoint: https://jsonplaceholder.typicode.com/comments
    """

    def test_get_all_comments_status_200(self, comments_api):
        """TC-034: GET /comments returns 200 OK"""
        response = comments_api.get_all_comments()
        comments_api.assert_status_code(response, 200)

    def test_get_all_comments_returns_500(self, comments_api):
        """TC-035: GET /comments returns exactly 500 comments"""
        response = comments_api.get_all_comments()
        data = response.json()
        assert len(data) == 500, f"Expected 500 comments, got {len(data)}"

    def test_get_comment_by_id_status_200(self, comments_api):
        """TC-036: GET /comments/1 returns 200 OK"""
        response = comments_api.get_comment_by_id(1)
        comments_api.assert_status_code(response, 200)

    def test_get_comment_has_required_fields(self, comments_api):
        """TC-037: GET /comments/1 has all required fields"""
        response = comments_api.get_comment_by_id(1)
        data = response.json()
        for field in ["id", "postId", "name", "email", "body"]:
            assert field in data, f"Missing field: {field}"

    def test_get_comment_email_is_valid(self, comments_api):
        """TC-038: GET /comments/1 email field has valid format"""
        response = comments_api.get_comment_by_id(1)
        data = response.json()
        assert "@" in data["email"], f"Invalid email: {data['email']}"

    def test_get_comments_by_post_id(self, comments_api):
        """TC-039: GET /comments?postId=1 returns comments for post 1"""
        response = comments_api.get_comments_by_post(1)
        comments_api.assert_status_code(response, 200)
        data = response.json()
        assert len(data) > 0, "Should have comments for postId=1"
        for comment in data:
            assert comment["postId"] == 1, \
                f"Comment postId mismatch: {comment['postId']}"

    def test_get_invalid_comment_returns_404(self, comments_api):
        """TC-040: GET /comments/9999 returns 404 Not Found"""
        response = comments_api.get_comment_by_id(9999)
        comments_api.assert_status_code(response, 404)

    def test_create_comment_status_201(self, comments_api, new_comment_data):
        """TC-041: POST /comments returns 201 Created"""
        response = comments_api.create_comment(
            new_comment_data["post_id"],
            new_comment_data["name"],
            new_comment_data["email"],
            new_comment_data["body"]
        )
        comments_api.assert_status_code(response, 201)

    def test_create_comment_body_matches(self, comments_api, new_comment_data):
        """TC-042: POST /comments response body matches request"""
        response = comments_api.create_comment(
            new_comment_data["post_id"],
            new_comment_data["name"],
            new_comment_data["email"],
            new_comment_data["body"]
        )
        data = response.json()
        assert data["body"] == new_comment_data["body"], \
            f"Body mismatch: {data['body']}"

    def test_comments_response_time(self, comments_api):
        """TC-043: GET /comments responds within 3 seconds"""
        response = comments_api.get_all_comments()
        comments_api.assert_response_time(response, max_seconds=3.0)
