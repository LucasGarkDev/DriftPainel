import pandas as pd

from app.drift.detectors.categorical_detector import CategoricalDriftDetector


def test_categorical_drift_detects_category_change():
    detector = CategoricalDriftDetector()
    result = detector.detect("city", pd.Series(["A", "A", "B", "B"]), pd.Series(["C", "C", "D", "D"]))
    assert result.drift_detected is True
    assert result.details["new_categories"]


def test_categorical_drift_detects_new_categories():
    detector = CategoricalDriftDetector()
    result = detector.detect("segment", pd.Series(["A", "A", "A"]), pd.Series(["A", "B", "B"]))
    assert "B" in result.details["new_categories"]
