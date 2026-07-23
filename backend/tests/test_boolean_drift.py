import pandas as pd

from app.drift.detectors.boolean_detector import BooleanDriftDetector


def test_boolean_drift_detects_proportion_change():
    detector = BooleanDriftDetector()
    result = detector.detect("approved", pd.Series([True, True, True, False]), pd.Series([False, False, False, False]))
    assert result.drift_detected is True
    assert result.distance_metric and result.distance_metric > 0.5
