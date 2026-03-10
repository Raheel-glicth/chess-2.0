from __future__ import annotations

from app.services.analysis_service import MoveInsight


def select_puzzle_candidates(moves: list[MoveInsight], max_items: int = 5) -> list[MoveInsight]:
    tactical_mistakes = [
        move for move in moves if move.classification in {"blunder", "mistake"} and move.cp_loss >= 120
    ]
    tactical_mistakes.sort(key=lambda move: move.cp_loss, reverse=True)
    return tactical_mistakes[:max_items]


def classify_puzzle_theme(cp_loss: float, phase: str) -> tuple[str, str]:
    if phase == "opening":
        return ("opening trap awareness", "intermediate")
    if phase == "endgame":
        return ("endgame conversion", "advanced" if cp_loss > 220 else "intermediate")
    if cp_loss > 260:
        return ("tactical punishment", "advanced")
    return ("calculation discipline", "intermediate")

