from fastapi import APIRouter

from app.api.routes import analysis, analytics, games, health, insights, puzzles

api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
api_router.include_router(games.router, prefix="/games", tags=["games"])
api_router.include_router(analysis.router, prefix="/analysis", tags=["analysis"])
api_router.include_router(puzzles.router, prefix="/puzzles", tags=["puzzles"])
api_router.include_router(insights.router, prefix="/insights", tags=["insights"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["analytics"])

