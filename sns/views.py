from django.shortcuts import get_object_or_404, render
from .models import Post


def post_list(request):
    keyword = request.GET.get("q", "")
    print("検索キーワード:", keyword)

    if keyword:
        posts = Post.objects.filter(
            content__icontains=keyword
        ).order_by("-created_at")
    else:
        posts = Post.objects.all().order_by("-created_at")

    return render(request, "sns/post_list.html", {
        "posts": posts,
        "keyword": keyword,
    })


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, "sns/post_detail.html", {
        "post": post,
    })