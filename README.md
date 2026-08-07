# Python & MySQL Practice Lab

## 프로젝트 목적

Python 기초 문제 풀이와 MySQL SQL 실습을 하나의 Streamlit 웹 화면에서 관리하는 개인 학습용 프로젝트.

## 기술 스택

| 항목 | 내용 |
|------|------|
| Python | 3.12 이상 |
| 패키지 관리 | uv |
| 프론트엔드 | Streamlit |
| 데이터 처리 | pandas |
| DB 드라이버 | mysql-connector-python |
| 외부 MySQL | Aiven MySQL |
| 배포 | Render |
| 버전 관리 | GitHub |

## 프로젝트 구조

```
python-mysql-lab/
├─ app.py
├─ pyproject.toml
├─ uv.lock
├─ .env.example
├─ python_practice/
│  ├─ condition.py
│  ├─ basics.py
│  ├─ datatype.py
│  ├─ loop.py
│  └─ function.py
├─ db/
│  ├─ connection.py
│  ├─ query.py
│  └─ sql_validator.py
├─ sql/
│  └─ (select, where, order_by, group_by, having, join, subquery).sql
└─ .vscode/tasks.json
```

## 사전 준비

- Python 3.12 이상
- uv
- Git

## uv 설치 (Windows)

```bash
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## 프로젝트 설치

```bash
uv sync
```

## 환경변수 설정

`.env.example`을 복사하여 `.env` 파일을 생성한다.

```bash
copy .env.example .env
```

`.env` 파일에 Aiven MySQL 연결 정보를 입력한다.

```env
MYSQL_HOST=your-aiven-host.aivencloud.com
MYSQL_PORT=3306
MYSQL_USER=avnadmin
MYSQL_PASSWORD=your-password
MYSQL_DATABASE=defaultdb
APP_PASSWORD=your-app-password
ALLOW_WRITE_SQL=false
```

> `.env` 파일은 절대 Git에 커밋하지 않는다.

## 로컬 실행

```bash
uv run streamlit run app.py
```

브라우저: http://localhost:8501

## VS Code에서 실행

`Ctrl + Shift + P` → `Tasks: Run Task` → `Streamlit: Run App`

## Aiven MySQL 설정

Aiven Console에서 MySQL 서비스를 생성한 뒤 연결 정보를 `.env`에 입력한다.  
이 앱은 TLS 연결을 자동으로 활성화한다.

## GitHub 업로드

```bash
git init
git add .
git commit -m "init: Python & MySQL Practice Lab"
git remote add origin https://github.com/YOUR_USERNAME/python-mysql-lab.git
git push -u origin main
```

## Render 배포

**Runtime:** Python

**Build Command:**
```bash
pip install uv && uv sync --frozen
```

**Start Command:**
```bash
uv run streamlit run app.py --server.address 0.0.0.0 --server.port $PORT --server.headless true
```

## Render Environment Variables

| 변수 | 설명 |
|------|------|
| `MYSQL_HOST` | Aiven MySQL 호스트 |
| `MYSQL_PORT` | 포트 |
| `MYSQL_USER` | 사용자명 |
| `MYSQL_PASSWORD` | 비밀번호 |
| `MYSQL_DATABASE` | 데이터베이스명 |
| `APP_PASSWORD` | 앱 접근 비밀번호 |
| `ALLOW_WRITE_SQL` | `false` (기본값 권장) |

## 보안 주의사항

- `.env` 파일은 절대 커밋하지 않는다.
- DB 비밀번호를 코드에 하드코딩하지 않는다.
- 외부 배포 시 반드시 `APP_PASSWORD`를 설정한다.
- 외부 배포에서는 `ALLOW_WRITE_SQL=false` 유지를 권장한다.

## Docker

이 프로젝트에서는 Docker를 사용하지 않는다.
