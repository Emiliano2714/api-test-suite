"""
REST API Test Suite
API Under Test: JSONPlaceholder (https://jsonplaceholder.typicode.com)
Author: Emiliano Santa Cruz
"""

import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"


# ─────────────────────────────────────────────
#  GET /posts
# ─────────────────────────────────────────────

class TestGetPosts:

    def test_get_all_posts_status_code(self):
        """GET /posts should return 200 OK"""
        response = requests.get(f"{BASE_URL}/posts")
        assert response.status_code == 200

    def test_get_all_posts_returns_list(self):
        """GET /posts should return a list"""
        response = requests.get(f"{BASE_URL}/posts")
        data = response.json()
        assert isinstance(data, list)

    def test_get_all_posts_count(self):
        """GET /posts should return 100 posts"""
        response = requests.get(f"{BASE_URL}/posts")
        data = response.json()
        assert len(data) == 100

    def test_get_all_posts_structure(self):
        """Each post should have required fields"""
        response = requests.get(f"{BASE_URL}/posts")
        post = response.json()[0]
        required_fields = ["userId", "id", "title", "body"]
        for field in required_fields:
            assert field in post, f"Missing field: {field}"

    def test_get_single_post_status_code(self):
        """GET /posts/1 should return 200 OK"""
        response = requests.get(f"{BASE_URL}/posts/1")
        assert response.status_code == 200

    def test_get_single_post_correct_id(self):
        """GET /posts/1 should return post with id 1"""
        response = requests.get(f"{BASE_URL}/posts/1")
        data = response.json()
        assert data["id"] == 1

    def test_get_nonexistent_post_returns_404(self):
        """GET /posts/99999 should return 404 Not Found"""
        response = requests.get(f"{BASE_URL}/posts/99999")
        assert response.status_code == 404


# ─────────────────────────────────────────────
#  POST /posts
# ─────────────────────────────────────────────

class TestCreatePost:

    def test_create_post_status_code(self):
        """POST /posts should return 201 Created"""
        payload = {"title": "Test Post", "body": "This is a test.", "userId": 1}
        response = requests.post(f"{BASE_URL}/posts", json=payload)
        assert response.status_code == 201

    def test_create_post_returns_id(self):
        """POST /posts should return the new post with an id"""
        payload = {"title": "Test Post", "body": "This is a test.", "userId": 1}
        response = requests.post(f"{BASE_URL}/posts", json=payload)
        data = response.json()
        assert "id" in data

    def test_create_post_reflects_payload(self):
        """POST /posts response should match the sent payload"""
        payload = {"title": "My Title", "body": "My Body", "userId": 5}
        response = requests.post(f"{BASE_URL}/posts", json=payload)
        data = response.json()
        assert data["title"] == payload["title"]
        assert data["body"] == payload["body"]
        assert data["userId"] == payload["userId"]

    def test_create_post_empty_payload(self):
        """POST /posts with empty payload should still return 201"""
        response = requests.post(f"{BASE_URL}/posts", json={})
        assert response.status_code == 201


# ─────────────────────────────────────────────
#  PUT /posts/:id
# ─────────────────────────────────────────────

class TestUpdatePost:

    def test_update_post_status_code(self):
        """PUT /posts/1 should return 200 OK"""
        payload = {"id": 1, "title": "Updated Title", "body": "Updated body.", "userId": 1}
        response = requests.put(f"{BASE_URL}/posts/1", json=payload)
        assert response.status_code == 200

    def test_update_post_reflects_changes(self):
        """PUT /posts/1 response should reflect updated values"""
        payload = {"id": 1, "title": "Updated Title", "body": "Updated body.", "userId": 1}
        response = requests.put(f"{BASE_URL}/posts/1", json=payload)
        data = response.json()
        assert data["title"] == "Updated Title"
        assert data["body"] == "Updated body."


# ─────────────────────────────────────────────
#  DELETE /posts/:id
# ─────────────────────────────────────────────

class TestDeletePost:

    def test_delete_post_status_code(self):
        """DELETE /posts/1 should return 200 OK"""
        response = requests.delete(f"{BASE_URL}/posts/1")
        assert response.status_code == 200

    def test_delete_post_returns_empty_body(self):
        """DELETE /posts/1 should return an empty object"""
        response = requests.delete(f"{BASE_URL}/posts/1")
        data = response.json()
        assert data == {}


# ─────────────────────────────────────────────
#  GET /users
# ─────────────────────────────────────────────

class TestGetUsers:

    def test_get_all_users_status_code(self):
        """GET /users should return 200 OK"""
        response = requests.get(f"{BASE_URL}/users")
        assert response.status_code == 200

    def test_get_all_users_count(self):
        """GET /users should return 10 users"""
        response = requests.get(f"{BASE_URL}/users")
        data = response.json()
        assert len(data) == 10

    def test_get_user_structure(self):
        """Each user should have required fields including nested address"""
        response = requests.get(f"{BASE_URL}/users")
        user = response.json()[0]
        required_fields = ["id", "name", "username", "email", "address", "phone", "website"]
        for field in required_fields:
            assert field in user, f"Missing field: {field}"
        assert "city" in user["address"]

    def test_get_user_email_format(self):
        """All user emails should contain '@'"""
        response = requests.get(f"{BASE_URL}/users")
        users = response.json()
        for user in users:
            assert "@" in user["email"], f"Invalid email for user {user['id']}"


# ─────────────────────────────────────────────
#  GET /comments
# ─────────────────────────────────────────────

class TestGetComments:

    def test_get_comments_by_post_status_code(self):
        """GET /comments?postId=1 should return 200 OK"""
        response = requests.get(f"{BASE_URL}/comments", params={"postId": 1})
        assert response.status_code == 200

    def test_get_comments_by_post_returns_correct_post(self):
        """All comments returned should belong to postId=1"""
        response = requests.get(f"{BASE_URL}/comments", params={"postId": 1})
        comments = response.json()
        for comment in comments:
            assert comment["postId"] == 1

    def test_get_comments_email_format(self):
        """All comment emails should be valid"""
        response = requests.get(f"{BASE_URL}/comments", params={"postId": 1})
        comments = response.json()
        for comment in comments:
            assert "@" in comment["email"]


# ─────────────────────────────────────────────
#  Response time checks
# ─────────────────────────────────────────────

class TestResponseTime:

    def test_posts_response_time(self):
        """GET /posts should respond in under 3 seconds"""
        response = requests.get(f"{BASE_URL}/posts")
        assert response.elapsed.total_seconds() < 3

    def test_users_response_time(self):
        """GET /users should respond in under 3 seconds"""
        response = requests.get(f"{BASE_URL}/users")
        assert response.elapsed.total_seconds() < 3


if __name__ == "__main__":
    pytest.main([__file__, "-v"])