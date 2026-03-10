from __future__ import annotations

from collections import defaultdict
from datetime import datetime

from app.models.analysis import GameAnalysisSummary


def build_analytics_payload(summaries: list[GameAnalysisSummary]) -> dict:
    if not summaries:
        return {
            "games_analyzed": 0,
            "average_accuracy": 0.0,
            "average_blunders": 0.0,
            "weakest_phase": "opening",
            "trend": [],
        }

    games_analyzed = len(summaries)
    average_accuracy = round(sum(summary.accuracy for summary in summaries) / games_analyzed, 2)
    average_blunders = round(sum(summary.blunders for summary in summaries) / games_analyzed, 2)

    phase_means = {
        "opening": sum(summary.opening_score for summary in summaries) / games_analyzed,
        "middlegame": sum(summary.middlegame_score for summary in summaries) / games_analyzed,
        "endgame": sum(summary.endgame_score for summary in summaries) / games_analyzed,
    }
    weakest_phase = min(phase_means, key=phase_means.get)

    buckets: dict[str, list[float]] = defaultdict(list)
    for summary in summaries:
        week_key = _week_key(summary.generated_at)
        buckets[week_key].append(summary.accuracy)

    trend = [
        {"week": week, "accuracy": round(sum(values) / len(values), 2)}
        for week, values in sorted(buckets.items())
    ]

    return {
        "games_analyzed": games_analyzed,
        "average_accuracy": average_accuracy,
        "average_blunders": average_blunders,
        "weakest_phase": weakest_phase,
        "trend": trend,
    }


def _week_key(value: datetime) -> str:
    iso = value.isocalendar()
    return f"{iso.year}-W{iso.week:02d}"

