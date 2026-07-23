import pandas as pd

from app.drift.detectors.datetime_detector import DatetimeDriftDetector


def test_datetime_drift_detects_temporal_shift():
    detector = DatetimeDriftDetector()
    train = pd.Series(["2024-01-01", "2024-01-02", "2024-01-03", "2024-01-04"])
    current = pd.Series(["2024-08-01", "2024-08-02", "2024-08-03", "2024-08-04"])
    result = detector.detect("event_date", train, current)
    assert result.drift_detected is True
    assert result.severity_score >= 50
