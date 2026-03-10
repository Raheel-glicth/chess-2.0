from __future__ import annotations

from dataclasses import dataclass
from io import StringIO

import chess
import chess.pgn

from app.services.stockfish_service import StockfishEvaluator
from app.services.weakness_service import build_weakness_profile


@dataclass(slots=True)
class MoveInsight:
    ply: int
    san: str
    fen: str
    eval_before: float
    eval_after: float
    cp_loss: float
    classification: str
    phase: str
    best_move: str


@dataclass(slots=True)
class GameInsight:
    moves: list[MoveInsight]
    accuracy: float
    blunders: int
    mistakes: int
    inaccuracies: int
    opening_score: float
    middlegame_score: float
    endgame_score: float
    weakness_profile: str


def analyze_pgn_game(pgn_text: str) -> GameInsight:
    game = chess.pgn.read_game(StringIO(pgn_text))
    if game is None:
        raise ValueError("Invalid PGN content: no game found.")

    board = game.board()
    evaluator = StockfishEvaluator()

    moves: list[MoveInsight] = []
    blunders = mistakes = inaccuracies = 0

    penalties = {"opening": [], "middlegame": [], "endgame": []}
    blunders_by_phase = {"opening": 0, "middlegame": 0, "endgame": 0}
    mistakes_by_phase = {"opening": 0, "middlegame": 0, "endgame": 0}
    inaccuracies_by_phase = {"opening": 0, "middlegame": 0, "endgame": 0}

    for ply, move in enumerate(game.mainline_moves(), start=1):
        fen_before = board.fen()
        san = board.san(move)
        eval_before = evaluator.evaluate_cp(board)
        mover_is_white = board.turn

        best_move = evaluator.best_move_uci(board)
        board.push(move)
        eval_after = evaluator.evaluate_cp(board)

        cp_loss = _compute_cp_loss(eval_before, eval_after, mover_is_white)
        classification = _classify_move(cp_loss)
        phase = _phase_for_position(board, ply)

        if classification == "blunder":
            blunders += 1
            blunders_by_phase[phase] += 1
        elif classification == "mistake":
            mistakes += 1
            mistakes_by_phase[phase] += 1
        elif classification == "inaccuracy":
            inaccuracies += 1
            inaccuracies_by_phase[phase] += 1

        penalties[phase].append(cp_loss)
        moves.append(
            MoveInsight(
                ply=ply,
                san=san,
                fen=fen_before,
                eval_before=eval_before,
                eval_after=eval_after,
                cp_loss=cp_loss,
                classification=classification,
                phase=phase,
                best_move=best_move,
            )
        )

    evaluator.close()

    total_loss = sum(move.cp_loss for move in moves)
    move_count = max(len(moves), 1)
    accuracy = max(0.0, 100 - (total_loss / move_count) / 2.5)

    phase_scores = {
        "opening": _phase_score(penalties["opening"]),
        "middlegame": _phase_score(penalties["middlegame"]),
        "endgame": _phase_score(penalties["endgame"]),
    }

    weakness_profile = build_weakness_profile(
        blunders_by_phase=blunders_by_phase,
        mistakes_by_phase=mistakes_by_phase,
        inaccuracies_by_phase=inaccuracies_by_phase,
        phase_scores=phase_scores,
    )

    return GameInsight(
        moves=moves,
        accuracy=round(accuracy, 2),
        blunders=blunders,
        mistakes=mistakes,
        inaccuracies=inaccuracies,
        opening_score=phase_scores["opening"],
        middlegame_score=phase_scores["middlegame"],
        endgame_score=phase_scores["endgame"],
        weakness_profile=weakness_profile,
    )


def _compute_cp_loss(eval_before: float, eval_after: float, mover_is_white: bool) -> float:
    before = eval_before if mover_is_white else -eval_before
    after = eval_after if mover_is_white else -eval_after
    return round(max(0.0, before - after), 2)


def _classify_move(cp_loss: float) -> str:
    if cp_loss >= 300:
        return "blunder"
    if cp_loss >= 120:
        return "mistake"
    if cp_loss >= 60:
        return "inaccuracy"
    if cp_loss >= 20:
        return "bookish"
    return "excellent"


def _phase_for_position(board: chess.Board, ply: int) -> str:
    pieces_remaining = len(board.piece_map())
    if ply <= 20:
        return "opening"
    if pieces_remaining <= 10:
        return "endgame"
    return "middlegame"


def _phase_score(values: list[float]) -> float:
    if not values:
        return 90.0
    average_loss = sum(values) / len(values)
    return round(max(0.0, 100 - average_loss / 2.2), 2)

