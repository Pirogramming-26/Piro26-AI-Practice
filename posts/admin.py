from django.contrib import admin

from .models import Bookmark, Post

admin.site.register(Post)
admin.site.register(Bookmark)
