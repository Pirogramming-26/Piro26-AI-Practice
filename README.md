# 미니 피로그램 (1/5 AI 개발 도구 실전 실습용)

로그인과 게시글 목록만 있는 작은 Django 사이트입니다.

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

http://127.0.0.1:8000 에 접속해서 게시글 3개가 보이면 성공입니다.

- 아이디: piro1, piro2
- 비밀번호: piro1234!

## 브랜치

| 브랜치 | 내용 |
| --- | --- |
| `main` | 실습: 북마크 기능 추가하기 |
| `practice-bugs` | AI가 짠 코드에서 버그 3개 찾기 |

### practice-bugs 브랜치로 옮기기

main에서 하던 작업을 먼저 커밋한 다음 아래를 실행해주세요. DB를 새로 만들지 않으면 에러가 날 수 있습니다.

```bash
git switch practice-bugs
rm db.sqlite3
python manage.py migrate
python manage.py seed
python manage.py runserver
```
