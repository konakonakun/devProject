
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import PostForm


@login_required
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('timeline')
    else:
        form = PostForm()

    return render(request, 'sns/post_form.html', {'form': form})
