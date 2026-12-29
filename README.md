# 취향 카드 (1/5 AI 개발 도구 실전 실습용)

좋아하는 것을 카드로 소개하는 작은 Django 사이트입니다. 지금은 로그인과 카드 목록만 있습니다.

## 실행 방법

### 1. 가상환경 만들기

```bash
# WINDOW (Git Bash)
python -m venv venv
source venv/Scripts/activate

# MAC
python3 -m venv venv
source venv/bin/activate
```

### 2. 설치하고 실행하기

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py seed
python manage.py runserver
```

http://127.0.0.1:8000 에 접속해서 카드 6장이 보이면 성공입니다.

- 아이디: piro1, piro2
- 비밀번호: piro1234!

### 3. 내 취향 카드 추가하기 (선택)

```bash
python manage.py createsuperuser
```

만든 계정으로 http://127.0.0.1:8000/admin 에 들어가서 Card를 추가하면 됩니다.

