from app.domain.entities import FeatureDrift
from app.domain.enums import DriftDecision, SeverityLabel
from app.utils.stats_utils import clamp


class SeverityScoringService:
    CRITICAL_KEYWORDS = (
        "target",
        "label",
        "score",
        "prediction",
        "income",
        "revenue",
        "churn",
        "default",
        "risco",
        "risk",
    )

    def feature_score(
        self,
        statistical_distance_score: float,
        p_value_score: float,
        missingness_drift_score: float,
        cardinality_or_category_shift_score: float,
    ) -> float:
        return round(
            clamp(
                statistical_distance_score * 0.45
                + p_value_score * 0.25
                + missingness_drift_score * 0.15
                + cardinality_or_category_shift_score * 0.15
            ),
            2,
        )

    def p_value_score(self, p_value: float | None) -> float:
        if p_value is None:
            return 0.0
        if p_value < 0.001:
            return 100.0
        if p_value < 0.01:
            return 80.0
        if p_value < 0.05:
            return 60.0
        if p_value < 0.10:
            return 25.0
        return 0.0

    def missingness_score(self, train_missing_rate: float, current_missing_rate: float) -> float:
        return clamp(abs(current_missing_rate - train_missing_rate) * 250)

    def label(self, score: float) -> SeverityLabel:
        if score < 25:
            return SeverityLabel.NONE
        if score < 50:
            return SeverityLabel.LOW
        if score < 75:
            return SeverityLabel.MODERATE
        if score < 90:
            return SeverityLabel.HIGH
        return SeverityLabel.SEVERE

    def overall_score(self, features: list[FeatureDrift]) -> float:
        if not features:
            return 0.0
        sorted_features = sorted(features, key=lambda item: item.severity_score, reverse=True)
        weighted_total = 0.0
        weight_total = 0.0
        for index, feature in enumerate(sorted_features):
            weight = 1.5 if index == 0 else 1.25 if index in {1, 2} else 1.0
            weighted_total += feature.severity_score * weight
            weight_total += weight
        return round(clamp(weighted_total / max(weight_total, 1.0)), 2)

    def decision(self, overall_score: float, features: list[FeatureDrift]) -> DriftDecision:
        if not features:
            return DriftDecision.NO_ACTION
        high_or_severe = [
            feature
            for feature in features
            if feature.severity_label in {SeverityLabel.HIGH, SeverityLabel.SEVERE}
        ]
        if len(high_or_severe) / len(features) > 0.30:
            return DriftDecision.RETRAIN
        if any(self.is_critical_feature(feature.feature_name) and feature.severity_score >= 90 for feature in features):
            return DriftDecision.RETRAIN
        if overall_score >= 70:
            return DriftDecision.RETRAIN
        if overall_score >= 40:
            return DriftDecision.MONITOR
        return DriftDecision.NO_ACTION

    def is_critical_feature(self, feature_name: str) -> bool:
        lowered = feature_name.lower()
        return any(keyword in lowered for keyword in self.CRITICAL_KEYWORDS)
