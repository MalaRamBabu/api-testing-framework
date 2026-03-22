from utils.base_api import BaseAPI


class CommentsAPI(BaseAPI):
    """
    API module for /comments endpoint
    Docs: https://jsonplaceholder.typicode.com
    """

    ENDPOINT = "/comments"

    def get_all_comments(self):
        """GET /comments — fetch all comments"""
        return self.get(self.ENDPOINT)

    def get_comment_by_id(self, comment_id):
        """GET /comments/{id} — fetch single comment"""
        return self.get(f"{self.ENDPOINT}/{comment_id}")

    def get_comments_by_post(self, post_id):
        """GET /comments?postId={id} — fetch comments for a post"""
        return self.get(self.ENDPOINT, params={"postId": post_id})

    def create_comment(self, post_id, name, email, body):
        """POST /comments — create a new comment"""
        return self.post(self.ENDPOINT, body={
            "postId": post_id,
            "name":   name,
            "email":  email,
            "body":   body
        })
