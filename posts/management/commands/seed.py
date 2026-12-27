from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from posts.models import Post


class Command(BaseCommand):
    help = '실습용 계정 2개와 게시글 3개를 만듭니다.'

    def handle(self, *args, **options):
        User = get_user_model()
        users = []
        for name in ['piro1', 'piro2']:
            user, created = User.objects.get_or_create(username=name)
            if created:
                user.set_password('piro1234!')
                user.save()
            users.append(user)

        if not Post.objects.exists():
            Post.objects.create(author=users[0], content='오늘 점심은 라멘 🍜')
            Post.objects.create(author=users[1], content='Django 과제 끝!')
            Post.objects.create(author=users[0], content='산책하기 좋은 날')

        self.stdout.write(self.style.SUCCESS('완료! 아이디 piro1, piro2 / 비밀번호 piro1234!'))
