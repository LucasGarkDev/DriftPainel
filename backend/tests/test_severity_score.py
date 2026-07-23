from app.domain.entities import FeatureDrift
from app.domain.enums import FeatureType, SeverityLabel
from app.drift.scoring.severity_scoring import SeverityScoringService


def test_feature_score_range_and_labels():
    scoring = SeverityScoringService()
    score = scoring.feature_score(100, 100, 100, 100)
    assert 0 <= score <= 100
    assert scoring.label(score) == SeverityLabel.SEVERE
    assert scoring.label(55) == SeverityLabel.MODERATE


def test_overall_score_weights_top_features():
    scoring = SeverityScoringService()
    features = [
        FeatureDrift("a", FeatureType.NUMERIC, True, 90, SeverityLabel.SEVERE, "x", None, None, 0, 0),
        FeatureDrift("b", FeatureType.NUMERIC, False, 10, SeverityLabel.NONE, "x", None, None, 0, 0),
    ]
    assert scoring.overall_score(features) > 40
