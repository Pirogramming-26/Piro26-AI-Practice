from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Bookmark, Post


def post_list(request):
    posts = Post.objects.select_related('author').prefetch_related('bookmarks').order_by('-id')
    bookmarked_ids = set()
    if request.user.is_authenticated:
        bookmarked_ids = set(request.user.bookmarks.values_list('post_id', flat=True))
    return render(request, 'posts/list.html', {'posts': posts, 'bookmarked_ids': bookmarked_ids})


@login_required
@require_POST
def bookmark_toggle(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    bookmark_count = post.bookmarks.count()

    bookmark, created = Bookmark.objects.get_or_create(user=request.user, post=post)
    if not created:
        bookmark.delete()

    return JsonResponse({'bookmarked': created, 'bookmark_count': bookmark_count})


@login_required
def post_delete(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    post.delete()
    return redirect('posts:list')
