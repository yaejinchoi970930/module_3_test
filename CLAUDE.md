# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 프로젝트 개요

방화벽 로그 모니터링 웹 어드민 페이지

- Frontend: Next.js + Tailwind CSS + JavaScript
- Backend: Python FastAPI
- Database: SQLite

## 프로젝트 구조

```
/
├── frontend/          # Next.js 프론트엔드
├── backend/           # FastAPI 백엔드
└── database/          # SQLite 데이터베이스 파일
```

## 개발 환경 설정

### Frontend (Next.js)
```bash
cd frontend
npm install
npm run dev          # 개발 서버 실행 (http://localhost:3000)
npm run build        # 프로덕션 빌드
npm run start        # 프로덕션 서버 실행
npm run lint         # ESLint 실행
```

### Backend (FastAPI)
```bash
cd backend
python -m venv venv                    # 가상환경 생성
source venv/bin/activate               # Linux/Mac
# 또는
venv\Scripts\activate                  # Windows

pip install -r requirements.txt        # 의존성 설치
uvicorn main:app --reload             # 개발 서버 실행 (http://localhost:8000)
uvicorn main:app --reload --port 8080 # 포트 변경하여 실행
```

### 전체 개발 환경 실행
```bash
# Terminal 1: Frontend
cd frontend && npm run dev

# Terminal 2: Backend
cd backend && source venv/bin/activate && uvicorn main:app --reload
```

## 아키텍처

### Frontend
- Next.js App Router 사용
- Tailwind CSS로 스타일링
- API 통신은 backend의 REST API 호출

### Backend
- FastAPI로 RESTful API 제공
- SQLite 데이터베이스 연동
- CORS 설정으로 frontend와 통신
- 방화벽 로그 데이터 CRUD 처리

### Database
- SQLite 파일 기반 데이터베이스
- 방화벽 로그 정보 저장
- 백엔드에서 직접 접근

## API 엔드포인트 테스트

FastAPI는 자동으로 API 문서를 제공합니다:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
