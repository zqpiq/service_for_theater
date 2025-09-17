from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status
from django.urls import reverse

User = get_user_model()


class UserAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user_data = {
            "username": "testuser",
            "email": "test@test.com",
            "password": "strongpass",
            "first_name": "Test",
            "last_name": "User",
        }
        self.user = User.objects.create_user(**self.user_data)
        self.register_url = reverse("user:create")
        self.token_url = reverse("user:token_obtain_pair")
        self.token_refresh_url = reverse("user:token_refresh")
        self.token_verify_url = reverse("user:token_verify")
        self.manage_url = reverse("user:manage_user")

    def test_register_user(self):
        data = {
            "username": "newuser",
            "email": "new@test.com",
            "password": "newpass123",
            "first_name": "New",
            "last_name": "User",
        }
        res = self.client.post(self.register_url, data)
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username="newuser").exists())

    def test_register_user_short_password(self):
        data = self.user_data.copy()
        data["password"] = "123"
        res = self.client.post(self.register_url, data)
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)

    def test_token_obtain_pair(self):
        res = self.client.post(
            self.token_url,
            {"username": self.user.username, "password": self.user_data["password"]},
        )
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertIn("access", res.data)
        self.assertIn("refresh", res.data)
        self.access_token = res.data["access"]
        self.refresh_token = res.data["refresh"]

    def test_token_obtain_pair_wrong_password(self):
        res = self.client.post(
            self.token_url, {"username": self.user.username, "password": "wrongpass"}
        )
        self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_token_verify(self):
        res_token = self.client.post(
            self.token_url,
            {"username": self.user.username, "password": self.user_data["password"]},
        )
        token = res_token.data["access"]
        res = self.client.post(self.token_verify_url, {"token": token})
        self.assertEqual(res.status_code, status.HTTP_200_OK)

    def test_token_verify_invalid(self):
        res = self.client.post(self.token_verify_url, {"token": "invalidtoken"})
        self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_token_refresh(self):
        res_token = self.client.post(
            self.token_url,
            {"username": self.user.username, "password": self.user_data["password"]},
        )
        refresh = res_token.data["refresh"]
        res = self.client.post(self.token_refresh_url, {"refresh": refresh})
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertIn("access", res.data)

    def test_manage_user_unauthenticated(self):
        res = self.client.get(self.manage_url)
        self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_manage_user_authenticated(self):
        self.client.force_authenticate(user=self.user)
        res = self.client.get(self.manage_url)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(res.data["username"], self.user.username)

    def test_manage_user_update(self):
        self.client.force_authenticate(user=self.user)
        new_data = {"first_name": "Updated", "password": "newstrongpass"}
        res = self.client.patch(self.manage_url, new_data)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.user.refresh_from_db()
        self.assertEqual(self.user.first_name, "Updated")
        self.assertTrue(self.user.check_password("newstrongpass"))
