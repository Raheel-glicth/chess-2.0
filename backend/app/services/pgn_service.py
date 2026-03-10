from dataclasses import dataclass
from io import StringIO

import chess.pgn


@dataclass(slots=True)
class ParsedGame:
    white: str
    black: str
    result: str
    eco: str
    opening: str
    pgn_text: str
    moves_san: list[str]


def parse_pgn_bundle(pgn_text: str) -> list[ParsedGame]:
    stream = StringIO(pgn_text.strip())
    parsed_games: list[ParsedGame] = []

    while True:
        game = chess.pgn.read_game(stream)
        if game is None:
            break

        exporter = chess.pgn.StringExporter(headers=True, variations=False, comments=False)
        game_text = game.accept(exporter)
        board = game.board()
        moves: list[str] = []
        for move in game.mainline_moves():
            moves.append(board.san(move))
            board.push(move)

        parsed_games.append(
            ParsedGame(
                white=game.headers.get("White", "Unknown"),
                black=game.headers.get("Black", "Unknown"),
                result=game.headers.get("Result", "*"),
                eco=game.headers.get("ECO", "Unknown"),
                opening=game.headers.get("Opening", "Unknown"),
                pgn_text=game_text,
                moves_san=moves,
            )
        )

    return parsed_games

