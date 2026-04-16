POST_STATUS_ACTIVE = 1

class PostService:
    def __init__(self, db_connection):
        self.db = db_connection

    def add_like_to_post(self, user_id: int, post: object):
        """Menangani logika pemberian like pada postingan."""
        if not self._is_post_active(post):
            return False

        post.likes += 1
        self._update_likes_in_database(post.id, post.likes)
        self._send_like_notification(user_id)
        return True

    def _is_post_active(self, post):
        return post.status == POST_STATUS_ACTIVE

    def _update_likes_in_database(self, post_id, like_count):
        query = "UPDATE posts SET likes = %s WHERE id = %s"
        self.db.execute(query, (like_count, post_id))

    def _send_like_notification(self, user_id):
        print(f"Notification: User {user_id} liked your post.")