from django import forms
from devProject.testApp.models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["content"]