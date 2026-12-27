from django.shortcuts import render

from .models import Post


def post_list(request):
    posts = Post.objects.select_related('author').order_by('-id')
    return render(request, 'posts/list.html', {'posts': posts})
