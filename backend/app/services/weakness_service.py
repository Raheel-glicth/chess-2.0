from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

import joblib
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

from app.core.config import get_settings

PHASES = ("opening", "middlegame", "endgame")
FEATURE_KEYS = [
    "opening_blunders",
    "middlegame_blunders",
    "endgame_blunders",
    "opening_mistakes",
    "middlegame_mistakes",
    "endgame_mistakes",
    "opening_inaccuracies",
    "middlegame_inaccuracies",
    "endgame_inaccuracies",
    "opening_score",
    "middlegame_score",
    "endgame_score",
]

DEFAULT_PROTOTYPES = np.array(
    [
        [4, 2, 1, 7, 4, 2, 8, 4, 2, 55, 66, 71],  # Opening instability.
        [1, 5, 2, 2, 8, 4, 3, 9, 4, 76, 54, 70],  # Tactical blindness.
        [1, 2, 6, 2, 3, 9, 2, 4, 10, 78, 70, 52],  # Endgame technique.
    ],
    dtype=float,
)

DEFAULT_PATTERN_MAP = {
    0: "opening-instability",
    1: "middlegame-tactics",
    2: "endgame-technique",
}


@dataclass(slots=True)
class WeaknessBundle:
    scaler: StandardScaler
    model: KMeans
    cluster_labels: dict[int, str]


_bundle_cache: WeaknessBundle | None = None


def build_weakness_profile(
    blunders_by_phase: dict[str, int],
    mistakes_by_phase: dict[str, int],
    inaccuracies_by_phase: dict[str, int],
    phase_scores: dict[str, float],
) -> str:
    feature_vector = np.array(
        [
            blunders_by_phase.get("opening", 0),
            blunders_by_phase.get("middlegame", 0),
            blunders_by_phase.get("endgame", 0),
            mistakes_by_phase.get("opening", 0),
            mistakes_by_phase.get("middlegame", 0),
            mistakes_by_phase.get("endgame", 0),
            inaccuracies_by_phase.get("opening", 0),
            inaccuracies_by_phase.get("middlegame", 0),
            inaccuracies_by_phase.get("endgame", 0),
            phase_scores.get("opening", 75.0),
            phase_scores.get("middlegame", 75.0),
            phase_scores.get("endgame", 75.0),
        ],
        dtype=float,
    )

    bundle = _load_bundle()
    scaled = bundle.scaler.transform([feature_vector])
    cluster = int(bundle.model.predict(scaled)[0])
    primary = bundle.cluster_labels.get(cluster, "balanced-growth")

    weakest_phase = min(PHASES, key=lambda phase: phase_scores.get(phase, 0.0))

    payload = {
        "primary_pattern": primary,
        "weakest_phase": weakest_phase,
        "phase_scores": phase_scores,
        "focus_points": _focus_points(primary, weakest_phase),
    }
    return json.dumps(payload)


def _load_bundle() -> WeaknessBundle:
    global _bundle_cache
    if _bundle_cache is not None:
        return _bundle_cache

    settings = get_settings()
    model_path = Path(settings.weakness_model_path)
    if model_path.exists():
        raw = joblib.load(model_path)
        scaler = raw.get("scaler")
        model = raw.get("model")
        cluster_labels = raw.get("cluster_labels")
        if isinstance(scaler, StandardScaler) and isinstance(model, KMeans) and isinstance(cluster_labels, dict):
            normalized_labels = {int(key): str(value) for key, value in cluster_labels.items()}
            _bundle_cache = WeaknessBundle(
                scaler=scaler,
                model=model,
                cluster_labels=normalized_labels,
            )
            return _bundle_cache

    _bundle_cache = _fallback_bundle()
    return _bundle_cache


def _fallback_bundle() -> WeaknessBundle:
    scaler = StandardScaler()
    scaled = scaler.fit_transform(DEFAULT_PROTOTYPES)
    model = KMeans(n_clusters=3, random_state=42, n_init="auto")
    labels = model.fit_predict(scaled)

    cluster_labels = {
        int(labels[0]): "opening-instability",
        int(labels[1]): "middlegame-tactics",
        int(labels[2]): "endgame-technique",
    }

    # Ensure all cluster ids are still mapped.
    for cluster_id in range(model.n_clusters):
        cluster_labels.setdefault(cluster_id, DEFAULT_PATTERN_MAP.get(cluster_id, "balanced-growth"))

    return WeaknessBundle(scaler=scaler, model=model, cluster_labels=cluster_labels)


def _focus_points(primary: str, weakest_phase: str) -> list[str]:
    base = {
        "opening-instability": [
            "Build a narrow, repeatable repertoire and review model games.",
            "Prioritize development and king safety over pawn grabs.",
        ],
        "middlegame-tactics": [
            "Train daily calculation on forcing lines (checks, captures, threats).",
            "Pause before each move and verify opponent tactical resources.",
        ],
        "endgame-technique": [
            "Drill king and pawn fundamentals plus rook endgame principles.",
            "Convert small advantages with active king and passed pawn plans.",
        ],
    }
    shared = ["Review one annotated master game weekly focused on your weakest phase."]
    return base.get(primary, ["Keep balanced training across all phases."]) + shared + [
        f"Allocate extra study volume to {weakest_phase}."
    ]

