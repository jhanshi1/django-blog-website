from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseRedirect
from blog.models import Post
from blog.forms import CommentForm

def blog_index(request):
    posts = Post.objects.all()
    return render(request, "blog/index.html", {"posts": posts})

def blog_category(request, category):
    posts = Post.objects.filter(categories__name__icontains=category)
    context = {"category": category,"posts": posts,}
    return render(request, "blog/category.html", context)

def blog_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = post.comments.all()
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.save()
            return HttpResponseRedirect(request.path_info)
    else:
        form = CommentForm()
    context = {"post": post,"comments": comments,"form": form,}
    return render(request, "blog/detail.html", context)