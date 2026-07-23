import pandas as pd
from scipy import stats

from app.domain.entities import FeatureDrift
from app.domain.enums import FeatureType
from app.drift.detectors.base_detector import BaseDriftDetector
from app.drift.scoring.severity_scoring import SeverityScoringService
from app.utils.dataframe_utils import coerce_series, summarize_series
from app.utils.stats_utils import clamp, missing_rate, safe_float


class BooleanDriftDetector(BaseDriftDetector):
    def __init__(self, significance_level: float = 0.05):
        self.significance_level = significance_level
        self.scoring = SeverityScoringService()

    def detect(self, feature_name: str, train: pd.Series, current: pd.Series) -> FeatureDrift:
        train_bool = coerce_series(train, FeatureType.BOOLEAN)
        current_bool = coerce_series(current, FeatureType.BOOLEAN)
        train_clean = train_bool.dropna()
        current_clean = current_bool.dropna()
        train_true_rate = float((train_clean == True).mean()) if len(train_clean) else 0.0  # noqa: E712
        current_true_rate = float((current_clean == True).mean()) if len(current_clean) else 0.0  # noqa: E712
        proportion_diff = abs(current_true_rate - train_true_rate)

        p_value = None
        if len(train_clean) > 0 and len(current_clean) > 0:
            contingency = [
                [(train_clean == True).sum() + 1e-6, (train_clean == False).sum() + 1e-6],  # noqa: E712
                [(current_clean == True).sum() + 1e-6, (current_clean == False).sum() + 1e-6],  # noqa: E712
            ]
            try:
                p_value = float(stats.chi2_contingency(contingency).pvalue)
            except ValueError:
                p_value = None

        train_missing = missing_rate(train_bool)
        current_missing = missing_rate(current_bool)
        score = self.scoring.feature_score(
            statistical_distance_score=clamp(proportion_diff * 150),
            p_value_score=self.scoring.p_value_score(p_value),
            missingness_drift_score=self.scoring.missingness_score(train_missing, current_missing),
            cardinality_or_category_shift_score=clamp(proportion_diff * 100),
        )
        label = self.scoring.label(score)
        drift_detected = (p_value is not None and p_value < self.significance_level) or score >= 50

        return FeatureDrift(
            feature_name=feature_name,
            feature_type=FeatureType.BOOLEAN,
            drift_detected=drift_detected,
            severity_score=score,
            severity_label=label,
            statistical_test="chi_square_boolean",
            p_value=safe_float(p_value),
            distance_metric=safe_float(proportion_diff),
            train_missing_rate=train_missing,
            current_missing_rate=current_missing,
            train_summary=summarize_series(train, FeatureType.BOOLEAN),
            current_summary=summarize_series(current, FeatureType.BOOLEAN),
            details={
                "train_true_rate": safe_float(train_true_rate),
                "current_true_rate": safe_float(current_true_rate),
                "proportion_diff": safe_float(proportion_diff),
            },
        )
