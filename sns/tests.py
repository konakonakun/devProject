
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from sns.models import Post


class PostModelTest(TestCase):
    def test_str_representation(self):
        user = User.objects.create_user(username="testuser", password="password")
        post = Post.objects.create(
            author=user,
            content="This is a test post that is very long.",
        )
        str_output = str(post)
        self.assertEqual(
            str_output,
            "testuser: This is a test post that is v..."
        )


class PostViewTest(TestCase):
    def test_post_list_status_code(self):
        url = reverse("sns:post_list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
