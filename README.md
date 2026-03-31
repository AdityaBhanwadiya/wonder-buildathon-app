# wonder-buildathon-app

Wireframe-driven buildathon app.

## Stack
- Frontend: Next.js + TypeScript + Tailwind CSS
- Backend: FastAPI (Python) + Uvicorn

## Repo structure
- `frontend/` Next.js app
- `backend/` FastAPI service

## Getting started

### Frontend
1. `cd frontend`
2. `npm install`
3. `npm run dev`

### Backend
1. `cd backend`
2. `python -m venv .venv && source .venv/bin/activate`
3. `pip install -r requirements.txt`
4. `uvicorn app.main:app --reload --port 8000`

## Dev URLs
- Frontend: http://localhost:3000
- Backend: http://localhost:8000
