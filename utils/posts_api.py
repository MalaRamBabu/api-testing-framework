from utils.base_api import BaseAPI


class PostsAPI(BaseAPI):
    """
    API module for /posts endpoint
    Docs: https://jsonplaceholder.typicode.com
    """

    ENDPOINT = "/posts"

    def get_all_posts(self):
        """GET /posts — fetch all posts"""
        return self.get(self.ENDPOINT)

    def get_post_by_id(self, post_id):
        """GET /posts/{id} — fetch single post"""
        return self.get(f"{self.ENDPOINT}/{post_id}")

    def get_posts_by_user(self, user_id):
        """GET /posts?userId={id} — fetch posts by user"""
        return self.get(self.ENDPOINT, params={"userId": user_id})

    def create_post(self, title, body, user_id):
        """POST /posts — create a new post"""
        return self.post(self.ENDPOINT, body={
            "title":  title,
            "body":   body,
            "userId": user_id
        })

    def update_post(self, post_id, title, body, user_id):
        """PUT /posts/{id} — full update of a post"""
        return self.put(f"{self.ENDPOINT}/{post_id}", body={
            "id":     post_id,
            "title":  title,
            "body":   body,
            "userId": user_id
        })

    def partial_update_post(self, post_id, title):
        """PATCH /posts/{id} — partial update of a post"""
        return self.patch(f"{self.ENDPOINT}/{post_id}", body={
            "title": title
        })

    def delete_post(self, post_id):
        """DELETE /posts/{id} — delete a post"""
        return self.delete(f"{self.ENDPOINT}/{post_id}")
