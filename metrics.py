# utils/metrics.py

import json

from utils.config import METRICS_PATH


def load_metrics():
    """Load saved model metrics."""

    with open(METRICS_PATH, "r") as file:
        return json.load(file)


def get_best_model(metrics):
    """Return model with highest accuracy."""

    best_model = max(
        metrics,
        key=lambda model: metrics[model]["Accuracy"]
    )

    return best_model
