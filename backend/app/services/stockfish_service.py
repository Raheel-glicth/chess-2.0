from __future__ import annotations

from contextlib import suppress

import chess
import chess.engine

from app.core.config import get_settings

PIECE_VALUES = {
    chess.PAWN: 100,
    chess.KNIGHT: 320,
    chess.BISHOP: 330,
    chess.ROOK: 500,
    chess.QUEEN: 900,
}


class StockfishEvaluator:
    def __init__(self):
        self.settings = get_settings()
        self._engine: chess.engine.SimpleEngine | None = None

    def _ensure_engine(self) -> chess.engine.SimpleEngine | None:
        if not self.settings.stockfish_path:
            return None
        if self._engine is None:
            with suppress(Exception):
                self._engine = chess.engine.SimpleEngine.popen_uci(self.settings.stockfish_path)
        return self._engine

    def evaluate_cp(self, board: chess.Board) -> float:
        engine = self._ensure_engine()
        if engine is None:
            return float(self._material_eval(board))

        try:
            info = engine.analyse(
                board,
                chess.engine.Limit(depth=self.settings.stockfish_depth, time=self.settings.stockfish_time_limit),
            )
            score = info["score"].pov(chess.WHITE)
            if score.is_mate():
                mate_distance = score.mate() or 0
                sign = 1 if mate_distance > 0 else -1
                return float(sign * 10000)
            return float(score.score(mate_score=10000) or 0)
        except Exception:
            return float(self._material_eval(board))

    def best_move_uci(self, board: chess.Board) -> str:
        engine = self._ensure_engine()
        if engine is None:
            return self._fallback_move(board)
        try:
            result = engine.play(
                board,
                chess.engine.Limit(depth=max(10, self.settings.stockfish_depth - 2), time=0.06),
            )
            return result.move.uci()
        except Exception:
            return self._fallback_move(board)

    def close(self) -> None:
        if self._engine is not None:
            with suppress(Exception):
                self._engine.quit()
            self._engine = None

    def _material_eval(self, board: chess.Board) -> int:
        score = 0
        for piece_type, value in PIECE_VALUES.items():
            score += len(board.pieces(piece_type, chess.WHITE)) * value
            score -= len(board.pieces(piece_type, chess.BLACK)) * value
        return score

    def _fallback_move(self, board: chess.Board) -> str:
        for move in board.legal_moves:
            if board.gives_check(move):
                return move.uci()
        with suppress(StopIteration):
            return next(iter(board.legal_moves)).uci()
        return "0000"

