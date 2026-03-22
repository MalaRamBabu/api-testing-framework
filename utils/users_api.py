from utils.base_api import BaseAPI


class UsersAPI(BaseAPI):
    """
    API module for /users endpoint
    Docs: https://jsonplaceholder.typicode.com
    """

    ENDPOINT = "/users"

    def get_all_users(self):
        """GET /users — fetch all users"""
        return self.get(self.ENDPOINT)

    def get_user_by_id(self, user_id):
        """GET /users/{id} — fetch single user"""
        return self.get(f"{self.ENDPOINT}/{user_id}")

    def get_user_posts(self, user_id):
        """GET /users/{id}/posts — fetch all posts by a user"""
        return self.get(f"{self.ENDPOINT}/{user_id}/posts")

    def get_user_todos(self, user_id):
        """GET /users/{id}/todos — fetch todos for a user"""
        return self.get(f"{self.ENDPOINT}/{user_id}/todos")

    def create_user(self, name, username, email):
        """POST /users — create a new user"""
        return self.post(self.ENDPOINT, body={
            "name":     name,
            "username": username,
            "email":    email
        })
