from __future__ import annotations

import argparse
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

FEATURE_COLUMNS = [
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
LABEL_COLUMN = "pattern_label"


def parse_args() -> argparse.Namespace:
    root = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description="Train weakness clustering bundle for ChatChess")
    parser.add_argument(
        "--dataset",
        type=Path,
        default=root / "data" / "weakness_training_sample.csv",
        help="CSV with weakness features and pattern_label",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=root / "artifacts" / "weakness_bundle.joblib",
        help="Path to save trained bundle",
    )
    parser.add_argument("--clusters", type=int, default=3, help="Number of KMeans clusters")
    return parser.parse_args()


def train(dataset_path: Path, output_path: Path, clusters: int = 3) -> None:
    frame = pd.read_csv(dataset_path)
    missing = [column for column in FEATURE_COLUMNS + [LABEL_COLUMN] if column not in frame.columns]
    if missing:
        raise ValueError(f"Dataset missing required columns: {missing}")

    x = frame[FEATURE_COLUMNS].astype(float).to_numpy()
    labels = frame[LABEL_COLUMN].astype(str).tolist()

    if len(frame) < clusters:
        raise ValueError("Dataset rows must be >= number of clusters.")

    scaler = StandardScaler()
    x_scaled = scaler.fit_transform(x)

    model = KMeans(n_clusters=clusters, random_state=42, n_init="auto")
    clusters_out = model.fit_predict(x_scaled)

    mapping = _derive_cluster_mapping(clusters_out, labels, clusters=clusters)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({"scaler": scaler, "model": model, "cluster_labels": mapping}, output_path)

    print(f"Saved ML bundle to: {output_path}")
    print(f"Cluster mapping: {mapping}")


def _derive_cluster_mapping(clusters_out: np.ndarray, labels: list[str], clusters: int) -> dict[int, str]:
    mapping: dict[int, str] = {}
    for cluster_id in range(clusters):
        indices = [index for index, value in enumerate(clusters_out.tolist()) if value == cluster_id]
        if not indices:
            mapping[cluster_id] = "balanced-growth"
            continue
        votes: dict[str, int] = {}
        for index in indices:
            votes[labels[index]] = votes.get(labels[index], 0) + 1
        mapping[cluster_id] = sorted(votes.items(), key=lambda item: item[1], reverse=True)[0][0]
    return mapping


if __name__ == "__main__":
    args = parse_args()
    train(dataset_path=args.dataset, output_path=args.output, clusters=args.clusters)
