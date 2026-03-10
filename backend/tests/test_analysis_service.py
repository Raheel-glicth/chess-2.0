import json

from app.services.analysis_service import analyze_pgn_game

SAMPLE_PGN = """
[Event "Training"]
[Site "Online"]
[Date "2026.01.01"]
[Round "?"]
[White "PlayerA"]
[Black "PlayerB"]
[Result "1-0"]
[ECO "B01"]
[Opening "Scandinavian Defense"]

1.e4 d5 2.exd5 Qxd5 3.Nc3 Qa5 4.d4 Nf6 5.Nf3 c6 6.Bc4 Bf5 7.O-O e6 8.Re1 Be7
9.Bd2 Qc7 10.Ne5 Nbd7 11.Bf4 Nxe5 12.Bxe5 Bd6 13.Bxf6 gxf6 14.Qh5 O-O-O 15.Qh4
Rhg8 16.Ne4 Rg4 17.Nxd6+ Qxd6 18.Qxf6 Rdg8 19.g3 R4g6 20.Qe5 Qxe5 21.dxe5 Bxc2
22.Re3 Rd8 23.Rc1 Bf5 24.f3 h5 25.Kf2 Rd2+ 26.Re2 Rxe2+ 27.Bxe2 h4 28.g4 Bxg4
29.fxg4 Rg5 30.Rc5 Kc7 31.Kf3 b6 32.Rc3 Rxe5 33.Kf4 f6 34.Bf3 c5 35.Rd3 Re1 36.g5
fxg5+ 37.Kxg5 Rb1 38.b3 Rb2 39.h3 Rxa2 40.Kxh4 Rf2 41.Kg3 Rf1 42.h4 b5 43.h5 c4
44.bxc4 bxc4 45.Rc3 a5 46.h6 Rg1+ 47.Bg2 Rd1 48.h7 Rd8 49.Rxc4+ Kd6 50.Ra4 Rh8
51.Rxa5 Rxh7 52.Be4 Rg7+ 53.Kf4 Rf7+ 54.Ke3 Rc7 55.Ra6+ Ke5 56.Ra5+ Kf6 57.Kf4
Rc1 58.Bf3 Rc4+ 59.Be4 Rb4 60.Ra7 e5+ 61.Kf3 Rb3+ 62.Kg4 Rb4 63.Ra6+ Ke7 64.Kf5
Rb5 65.Ra7+ Kd6 66.Ra6+ Kc5 67.Kxe5 Rb2 68.Ra5+ Kb6 69.Ra1 Re2 70.Rc1 1-0
"""


def test_analyze_pgn_game_returns_summary() -> None:
    result = analyze_pgn_game(SAMPLE_PGN)
    assert result.accuracy >= 0
    assert len(result.moves) > 30
    profile = json.loads(result.weakness_profile)
    assert "primary_pattern" in profile
    assert "weakest_phase" in profile

