import pytest
from utils.posts_api    import PostsAPI
from utils.users_api    import UsersAPI
from utils.comments_api import CommentsAPI


# ── API Fixtures ──────────────────────────────────────────────────────────────

@pytest.fixture(scope="session")
def posts_api():
    """Shared PostsAPI instance for entire test session"""
    return PostsAPI()


@pytest.fixture(scope="session")
def users_api():
    """Shared UsersAPI instance for entire test session"""
    return UsersAPI()


@pytest.fixture(scope="session")
def comments_api():
    """Shared CommentsAPI instance for entire test session"""
    return CommentsAPI()


# ── Test Data Fixtures ────────────────────────────────────────────────────────

@pytest.fixture
def new_post_data():
    return {
        "title":   "Automation Test Post",
        "body":    "This post was created by API automation test",
        "user_id": 1
    }

@pytest.fixture
def updated_post_data():
    return {
        "title":   "Updated Post Title",
        "body":    "Updated body content",
        "user_id": 1
    }

@pytest.fixture
def new_user_data():
    return {
        "name":     "Ram Babu",
        "username": "rambabu_qa",
        "email":    "rambabu@test.com"
    }

@pytest.fixture
def new_comment_data():
    return {
        "post_id": 1,
        "name":    "Test Comment",
        "email":   "tester@test.com",
        "body":    "This is an automated test comment"
    }
