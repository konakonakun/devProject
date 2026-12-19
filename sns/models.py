
from django.conf import settings
from django.db import models


class Post(models.Model):
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="posts",
    )
    content = models.TextField()
    status_badge = models.CharField(max_length=20, default="draft")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        short_content = self.content[:29] + "..." if len(self.content) > 29 else self.content
        return f"{self.author.username}: {short_content}"
