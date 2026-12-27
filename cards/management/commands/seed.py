from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from cards.models import Card

# (주인, 분류, 이모티콘, 제목, 한 줄 소개)
CARDS = [
    ('piro1', 'food', '🌶️', '떡볶이', '매운맛 3단계까지 가능'),
    ('piro2', 'animal', '🐈', '고양이', '지나가면 꼭 인사함'),
    ('piro1', 'hobby', '🌙', '밤 산책', '이어폰은 필수'),
    ('piro2', 'game', '🎲', '보드게임', '규칙 설명이 제일 재밌음'),
    ('piro1', 'music', '🎧', '비 오는 날 듣는 노래', '창문 열고 들으면 더 좋음'),
    ('piro2', 'etc', '🧦', '귀여운 양말', '짝은 가끔 안 맞음'),
]


class Command(BaseCommand):
    help = '실습용 계정 2개와 취향 카드를 만듭니다.'

    def handle(self, *args, **options):
        User = get_user_model()
        users = {}
        for name in ['piro1', 'piro2']:
            user, created = User.objects.get_or_create(username=name)
            if created:
                user.set_password('piro1234!')
                user.save()
            users[name] = user

        if not Card.objects.exists():
            for owner, category, emoji, title, intro in CARDS:
                Card.objects.create(
                    owner=users[owner], category=category, emoji=emoji, title=title, intro=intro,
                )

        self.stdout.write(self.style.SUCCESS('완료! 아이디 piro1, piro2 / 비밀번호 piro1234!'))
