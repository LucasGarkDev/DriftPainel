import pandas as pd

from app.drift.detectors.numeric_detector import NumericDriftDetector


def test_numeric_drift_detects_shift():
    detector = NumericDriftDetector()
    result = detector.detect("income", pd.Series([1, 2, 3, 4, 5]), pd.Series([100, 110, 120, 130, 140]))
    assert result.drift_detected is True
    assert result.severity_score >= 50


def test_numeric_drift_stable_distribution():
    detector = NumericDriftDetector()
    result = detector.detect("age", pd.Series([1, 2, 3, 4, 5]), pd.Series([1.1, 2.1, 3.1, 4.1, 5.1]))
    assert result.severity_score < 50
