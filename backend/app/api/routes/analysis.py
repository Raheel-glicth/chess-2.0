from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.models.analysis import GameAnalysisSummary, MoveAnalysis
from app.models.game import Game
from app.models.puzzle import Puzzle
from app.schemas.analysis import AnalysisResponse, GameSummaryRead, MoveAnalysisRead
from app.services.analysis_service import analyze_pgn_game
from app.services.puzzle_service import classify_puzzle_theme, select_puzzle_candidates

router = APIRouter()


@router.post("/{game_id}/run", response_model=AnalysisResponse)
def run_analysis(game_id: str, user_id: str, db: Session = Depends(get_db)) -> AnalysisResponse:
    game = db.get(Game, game_id)
    if game is None:
        raise HTTPException(status_code=404, detail="Game not found.")
    if game.user_id != user_id:
        raise HTTPException(status_code=403, detail="Game does not belong to user.")

    result = analyze_pgn_game(game.pgn_text)

    db.execute(delete(MoveAnalysis).where(MoveAnalysis.game_id == game.id))
    db.execute(delete(Puzzle).where(Puzzle.source_game_id == game.id))

    existing_summary = db.execute(
        select(GameAnalysisSummary).where(GameAnalysisSummary.game_id == game.id)
    ).scalar_one_or_none()
    if existing_summary:
        db.delete(existing_summary)

    move_rows: list[MoveAnalysis] = []
    for move in result.moves:
        row = MoveAnalysis(
            game_id=game.id,
            ply=move.ply,
            san=move.san,
            fen=move.fen,
            eval_before=move.eval_before,
            eval_after=move.eval_after,
            cp_loss=move.cp_loss,
            classification=move.classification,
            phase=move.phase,
        )
        move_rows.append(row)
        db.add(row)

    summary = GameAnalysisSummary(
        game_id=game.id,
        accuracy=result.accuracy,
        blunders=result.blunders,
        mistakes=result.mistakes,
        inaccuracies=result.inaccuracies,
        opening_score=result.opening_score,
        middlegame_score=result.middlegame_score,
        endgame_score=result.endgame_score,
        weakness_profile=result.weakness_profile,
    )
    db.add(summary)

    candidates = select_puzzle_candidates(result.moves)
    for move in candidates:
        theme, difficulty = classify_puzzle_theme(move.cp_loss, move.phase)
        db.add(
            Puzzle(
                user_id=game.user_id,
                source_game_id=game.id,
                fen=move.fen,
                side_to_move="w" if " w " in move.fen else "b",
                best_move=move.best_move,
                theme=theme,
                difficulty=difficulty,
                status="new",
            )
        )

    db.commit()
    db.refresh(summary)

    move_payload = [MoveAnalysisRead.model_validate(move) for move in move_rows]
    return AnalysisResponse(summary=GameSummaryRead.model_validate(summary), moves=move_payload)


@router.get("/{game_id}", response_model=AnalysisResponse)
def get_analysis(game_id: str, db: Session = Depends(get_db)) -> AnalysisResponse:
    summary = db.execute(
        select(GameAnalysisSummary).where(GameAnalysisSummary.game_id == game_id)
    ).scalar_one_or_none()
    if summary is None:
        raise HTTPException(status_code=404, detail="Analysis not found.")

    moves = db.execute(
        select(MoveAnalysis).where(MoveAnalysis.game_id == game_id).order_by(MoveAnalysis.ply.asc())
    ).scalars().all()
    return AnalysisResponse(
        summary=GameSummaryRead.model_validate(summary),
        moves=[MoveAnalysisRead.model_validate(move) for move in moves],
    )

