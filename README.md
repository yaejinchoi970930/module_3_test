# 방화벽 로그 모니터링 시스템

웹 기반 방화벽 로그 모니터링 및 관리 어드민 페이지

## 기술 스택

### Frontend
- **Framework**: Next.js 14.2.3 (React 18)
- **Styling**: Tailwind CSS
- **HTTP Client**: Axios
- **Icons**: Lucide React

### Backend
- **Framework**: FastAPI 0.109.0
- **ORM**: SQLAlchemy 2.0.25
- **Validation**: Pydantic 2.5.3
- **Server**: Uvicorn

### Database
- **Type**: SQLite
- **File**: `database/firewall_logs.db`

## 프로젝트 구조

```
.
├── frontend/              # Next.js 프론트엔드
│   ├── app/              # Next.js App Router
│   │   ├── api/          # API 클라이언트
│   │   ├── layout.js     # 루트 레이아웃
│   │   ├── page.js       # 메인 페이지
│   │   └── globals.css   # 글로벌 스타일
│   ├── components/       # React 컴포넌트
│   ├── public/           # 정적 파일
│   └── package.json      # 의존성 설정
│
├── backend/              # FastAPI 백엔드
│   ├── routers/          # API 라우터
│   │   └── logs.py       # 로그 CRUD 엔드포인트
│   ├── main.py           # FastAPI 앱
│   ├── models.py         # SQLAlchemy 모델
│   ├── schemas.py        # Pydantic 스키마
│   ├── crud.py           # CRUD 작업
│   ├── database.py       # DB 연결 설정
│   ├── config.py         # 환경 설정
│   └── requirements.txt  # Python 의존성
│
└── database/             # 데이터베이스
    ├── init_db.py        # DB 초기화 스크립트
    ├── README.md         # DB 문서
    └── firewall_logs.db  # SQLite 데이터베이스 (생성됨)
```

## 빠른 시작

### 1. 데이터베이스 초기화

```bash
cd database
python init_db.py
```

이 스크립트는:
- SQLite 데이터베이스 생성
- 테이블 스키마 생성
- 50개의 샘플 로그 데이터 생성

### 2. 백엔드 서버 시작

```bash
cd backend

# 가상환경 생성 (처음 한 번만)
python -m venv venv

# 가상환경 활성화
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 의존성 설치 (처음 한 번만)
pip install -r requirements.txt

# 서버 실행
uvicorn main:app --reload
```

백엔드 서버가 http://localhost:8000 에서 실행됩니다.

### 3. 프론트엔드 서버 시작

새 터미널을 열고:

```bash
cd frontend

# 의존성 설치 (처음 한 번만)
npm install

# 개발 서버 실행
npm run dev
```

프론트엔드가 http://localhost:3000 에서 실행됩니다.

## API 문서

백엔드 서버가 실행 중일 때 다음 URL에서 API 문서를 확인할 수 있습니다:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### 주요 엔드포인트

- `GET /health` - 헬스 체크
- `GET /api/v1/logs/` - 로그 목록 조회 (페이지네이션 & 필터링)
- `GET /api/v1/logs/{id}` - 특정 로그 조회
- `POST /api/v1/logs/` - 새 로그 생성
- `PATCH /api/v1/logs/{id}` - 로그 수정
- `DELETE /api/v1/logs/{id}` - 로그 삭제

## 주요 기능

### 현재 구현된 기능

✅ 프로젝트 초기 구조 설정
✅ 데이터베이스 스키마 설계
✅ RESTful API 구현 (CRUD)
✅ 프론트엔드 기본 구조
✅ 백엔드 연결 상태 확인

### 데이터베이스 스키마

방화벽 로그는 다음 정보를 포함합니다:

- 타임스탬프
- 출발지/목적지 IP 및 포트
- 프로토콜 (TCP/UDP/ICMP)
- 액션 (ALLOW/DENY/DROP)
- 패킷 크기
- 네트워크 인터페이스
- 규칙 ID
- 심각도 (LOW/MEDIUM/HIGH/CRITICAL)
- 처리 상태
- 추가 메모

## 개발 가이드

### Frontend 개발

```bash
cd frontend
npm run dev      # 개발 서버
npm run build    # 프로덕션 빌드
npm run start    # 프로덕션 서버
npm run lint     # ESLint 실행
```

### Backend 개발

```bash
cd backend
uvicorn main:app --reload          # 개발 서버 (자동 재시작)
uvicorn main:app --reload --port 8080  # 포트 변경
```

### 데이터베이스 관리

```bash
# 데이터베이스 리셋
rm database/firewall_logs.db
python database/init_db.py

# SQLite CLI로 직접 접근
sqlite3 database/firewall_logs.db
```

## 환경 변수

### Frontend (.env.local)

```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Backend (.env)

```
DATABASE_URL=sqlite:///./firewall_logs.db
API_V1_PREFIX=/api/v1
PROJECT_NAME=Firewall Log Monitor
DEBUG=True
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

## 문제 해결

### CORS 에러

백엔드의 `.env` 파일에서 `CORS_ORIGINS`에 프론트엔드 URL이 포함되어 있는지 확인하세요.

### 데이터베이스 연결 실패

1. `database/firewall_logs.db` 파일이 존재하는지 확인
2. `database/init_db.py`를 실행하여 데이터베이스 초기화

### 백엔드 연결 안됨

1. 백엔드 서버가 http://localhost:8000 에서 실행 중인지 확인
2. `http://localhost:8000/health` 엔드포인트 테스트

## 라이선스

이 프로젝트는 교육 목적으로 만들어졌습니다.
