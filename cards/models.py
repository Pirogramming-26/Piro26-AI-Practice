from django.conf import settings
from django.db import models


class Card(models.Model):
    class Category(models.TextChoices):
        FOOD = 'food', '음식'
        ANIMAL = 'animal', '동물'
        MUSIC = 'music', '음악'
        GAME = 'game', '게임'
        HOBBY = 'hobby', '취미'
        ETC = 'etc', '기타'

    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='cards')
    category = models.CharField(max_length=10, choices=Category.choices)
    emoji = models.CharField(max_length=10)
    title = models.CharField(max_length=30)
    intro = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Like(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='likes')
    card = models.ForeignKey(Card, on_delete=models.CASCADE, related_name='likes')
    score = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
