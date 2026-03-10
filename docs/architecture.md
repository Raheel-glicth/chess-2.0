# System Architecture

## Frontend Architecture (Next.js + TypeScript + Tailwind)

- App shell in `app/page.tsx`.
- Modular UI components:
  - `UploadPanel` for PGN ingestion.
  - `GameTable` for game inventory and analysis action.
  - `DashboardCards` for KPI analytics.
  - `PuzzleStudio` for tactical training board (`react-chessboard` + `chess.js`).
  - `InsightPanel` for AI coach summary and plan.
- Typed API layer in `lib/api.ts` and `lib/types.ts`.

## Backend Architecture (FastAPI + Service Layer)

- API routes in `app/api/routes`.
- Domain models in `app/models` with SQLAlchemy ORM.
- Service layer in `app/services`:
  - PGN parsing (`pgn_service`).
  - Engine evaluation (`stockfish_service`).
  - Game analysis (`analysis_service`).
  - ML-based weakness profiling (`weakness_service`).
  - Puzzle extraction (`puzzle_service`).
  - AI coaching (`coaching_service`).
  - Progress aggregation (`analytics_service`).

## Database Design (PostgreSQL Ready)

Core tables:
- `users`
- `games`
- `move_analyses`
- `game_analysis_summaries`
- `puzzles`
- `coaching_insights`

Relations:
- One user -> many games, puzzles, insights.
- One game -> many move analyses.
- One game -> one summary.
- One game -> many generated puzzles.

## ML / AI Components

- ML profiling:
  - Training pipeline in `backend/ml/train_weakness_model.py` using pandas + scikit-learn.
  - Dataset schema in `backend/ml/data/weakness_training_sample.csv`.
  - Saved artifact `backend/ml/artifacts/weakness_bundle.joblib` (scaler + KMeans + cluster label map).
  - Runtime inference in `app/services/weakness_service.py`.
- LLM coaching:
  - OpenRouter chat completion to transform profile + analytics into coaching summary and structured plan.
  - Deterministic fallback when API key is unavailable.

## External Services

- Stockfish UCI engine (optional path configurable by environment).
- OpenRouter API for natural-language coaching insights.
- PostgreSQL in production; SQLite fallback for local quickstart.

## System Diagram

```text
+------------------------+        HTTPS         +-----------------------+
| Next.js Frontend       | <------------------> | FastAPI API           |
| - Dashboard            |                      | - Route Layer         |
| - Upload + Analysis UI |                      | - Service Layer       |
| - Puzzles + Insights   |                      | - Orchestration       |
+------------------------+                      +-----------+-----------+
                                                            |
                      +-------------------------------------+----------------------------------+
                      |                                     |                                  |
                +-----v------+                        +-----v------+                     +-----v------+
                | PostgreSQL |                        | Stockfish  |                     | OpenRouter |
                | game data   |                        | eval engine|                     | LLM coach  |
                +------------+                        +------------+                     +------------+
```

## Folder Structure

```text
chatchesss/
  backend/
    app/
      api/routes/
      core/
      models/
      schemas/
      services/
      main.py
    tests/
    requirements.txt
  frontend/
    app/
    components/
    lib/
    package.json
  docs/
    architecture.md
  README.md
```
