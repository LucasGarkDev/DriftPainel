from app.domain.entities import FeatureDrift
from app.domain.enums import FeatureType, SeverityLabel
from app.drift.scoring.severity_scoring import SeverityScoringService


def feature(name: str, score: float, label: SeverityLabel):
    return FeatureDrift(name, FeatureType.NUMERIC, True, score, label, "ks", None, None, 0, 0)


def test_decision_thresholds():
    scoring = SeverityScoringService()
    assert scoring.decision(10, [feature("age", 10, SeverityLabel.NONE)]).value == "no_action"
    assert scoring.decision(45, [feature("age", 45, SeverityLabel.LOW)]).value == "monitor"
    assert scoring.decision(75, [feature("age", 75, SeverityLabel.HIGH)]).value == "retrain"


def test_critical_feature_forces_retrain():
    scoring = SeverityScoringService()
    assert scoring.decision(35, [feature("churn_score", 95, SeverityLabel.SEVERE)]).value == "retrain"
