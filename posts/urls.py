from django.urls import path

from . import views

app_name = 'posts'

urlpatterns = [
    path('', views.post_list, name='list'),
    path('<int:post_id>/bookmark/', views.bookmark_toggle, name='bookmark'),
    path('<int:post_id>/delete/', views.post_delete, name='delete'),
]
