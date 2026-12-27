from django.urls import path

from . import views

app_name = 'cards'

urlpatterns = [
    path('', views.card_list, name='list'),
    path('<int:card_id>/like/', views.card_like, name='like'),
    path('<int:card_id>/delete/', views.card_delete, name='delete'),
]
