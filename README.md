# ChatChess Premium Training Platform

Production-style monorepo for a premium chess improvement platform with PGN import, engine analysis, weakness detection, personalized puzzles, AI coaching, and progress analytics.

## Phase 1: Project Understanding

- Core goal: Transform player game history into a personalized training loop.
- Main features:
  - Import PGN games.
  - Analyze with Stockfish (or deterministic fallback when local engine path is absent).
  - Detect blunders/mistakes/inaccuracies by game phase.
  - Generate personalized puzzles from critical mistakes.
  - Create AI coaching insights via OpenRouter.
  - Track progress with analytics.
- User flow:
  - Upload PGN -> analyze game -> generate puzzles -> refresh coaching insight -> monitor trend metrics.
- Components:
  - Next.js frontend.
  - FastAPI backend.
  - PostgreSQL-ready SQLAlchemy models.
  - Stockfish + ML services.
  - OpenRouter integration for narrative coaching.

## Phase 2: System Architecture

Detailed architecture is in [docs/architecture.md](./docs/architecture.md).

## Phase 3: Development Plan

1. Foundation
   - Set monorepo layout (`frontend`, `backend`, `docs`).
   - Configure backend app settings, DB models, and API routing.
2. Core Backend Capabilities
   - PGN import endpoint.
   - Game analysis endpoint with mistake classification.
   - Puzzle generation pipeline.
   - Analytics and coaching insight endpoints.
3. Premium Frontend
   - Luxury-themed dashboard layout.
   - PGN import + game list + analyze actions.
   - Analytics cards, coaching panel, puzzle board.
4. Quality
   - Unit tests for PGN parsing and analysis output.
   - Setup docs, local run guide, environment template.

## Phase 4: Implementation Status

- Implemented backend API in `backend/app` and frontend website in `frontend/app`.
- Full MVP flow is wired and runnable locally.

## Phase 5: Code Review Summary

- Kept API/service boundaries clean for testability.
- Added deterministic engine fallback to avoid local hard dependency on Stockfish path.
- Isolated UI components for maintainability and clarity.

## Phase 6: Testing

### Backend

```powershell
cd backend
python -m venv .venv
. .venv/Scripts/Activate.ps1
pip install -r requirements.txt
pytest
python ml/train_weakness_model.py
uvicorn app.main:app --reload --port 8000
```

### Frontend

```powershell
cd frontend
npm install
npm run dev
```

Open `http://localhost:3000`.

## Phase 7: Next Improvements

- Performance:
  - Move analysis jobs to Celery/RQ workers with Redis queue.
  - Add caching for analytics snapshots.
- Scaling:
  - Shard analysis tasks by user tiers; run worker autoscaling.
  - Store PGN and analysis artifacts in object storage.
- Security:
  - Replace user_id input with real auth (JWT/session).
  - Add rate limiting, audit logs, and API key protection for OpenRouter.
- Architecture:
  - Introduce Alembic migrations and async SQLAlchemy.
  - Add event-driven orchestration for long-running analysis.

## ML and LLM Locations

- ML training script: `backend/ml/train_weakness_model.py`
- ML training data: `backend/ml/data/weakness_training_sample.csv`
- ML runtime inference: `backend/app/services/weakness_service.py`
- LLM coaching inference: `backend/app/services/coaching_service.py`
