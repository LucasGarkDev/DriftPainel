import math
from typing import Iterable

import numpy as np
import pandas as pd
from scipy.spatial.distance import jensenshannon


def clamp(value: float, minimum: float = 0.0, maximum: float = 100.0) -> float:
    if math.isnan(value) or math.isinf(value):
        return minimum
    return max(minimum, min(maximum, float(value)))


def safe_float(value) -> float | None:
    if value is None:
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    if math.isnan(number) or math.isinf(number):
        return None
    return number


def missing_rate(series: pd.Series) -> float:
    if len(series) == 0:
        return 0.0
    return float(series.isna().mean())


def relative_diff(a: float, b: float) -> float:
    denominator = max(abs(a), 1e-9)
    return abs(b - a) / denominator


def population_psi(expected: Iterable[float], actual: Iterable[float], bins: int = 10) -> float:
    expected_values = pd.Series(expected).dropna().astype(float)
    actual_values = pd.Series(actual).dropna().astype(float)
    if expected_values.empty or actual_values.empty:
        return 0.0
    quantiles = np.linspace(0, 1, bins + 1)
    edges = np.unique(np.quantile(expected_values, quantiles))
    if len(edges) < 3:
        edges = np.linspace(
            min(expected_values.min(), actual_values.min()),
            max(expected_values.max(), actual_values.max()),
            bins + 1,
        )
    if len(np.unique(edges)) < 3:
        return 0.0
    expected_counts, _ = np.histogram(expected_values, bins=edges)
    actual_counts, _ = np.histogram(actual_values, bins=edges)
    return psi_from_counts(expected_counts, actual_counts)


def psi_from_counts(expected_counts: Iterable[float], actual_counts: Iterable[float]) -> float:
    expected = np.asarray(list(expected_counts), dtype=float)
    actual = np.asarray(list(actual_counts), dtype=float)
    expected = expected / max(expected.sum(), 1.0)
    actual = actual / max(actual.sum(), 1.0)
    expected = np.clip(expected, 1e-6, None)
    actual = np.clip(actual, 1e-6, None)
    return float(np.sum((actual - expected) * np.log(actual / expected)))


def categorical_distribution(train: pd.Series, current: pd.Series) -> tuple[list[str], np.ndarray, np.ndarray]:
    train_counts = train.dropna().astype(str).value_counts()
    current_counts = current.dropna().astype(str).value_counts()
    categories = sorted(set(train_counts.index).union(set(current_counts.index)))
    if not categories:
        return [], np.array([]), np.array([])
    train_arr = np.array([train_counts.get(category, 0) for category in categories], dtype=float)
    current_arr = np.array([current_counts.get(category, 0) for category in categories], dtype=float)
    return categories, train_arr, current_arr


def categorical_js_distance(train: pd.Series, current: pd.Series) -> float:
    _, train_arr, current_arr = categorical_distribution(train, current)
    if train_arr.size == 0 or current_arr.size == 0:
        return 0.0
    train_prob = np.clip(train_arr / max(train_arr.sum(), 1.0), 1e-9, None)
    current_prob = np.clip(current_arr / max(current_arr.sum(), 1.0), 1e-9, None)
    return float(jensenshannon(train_prob, current_prob, base=2.0))
