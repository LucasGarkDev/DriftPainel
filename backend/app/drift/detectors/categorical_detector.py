import pandas as pd
from scipy import stats

from app.domain.entities import FeatureDrift
from app.domain.enums import FeatureType
from app.drift.detectors.base_detector import BaseDriftDetector
from app.drift.scoring.severity_scoring import SeverityScoringService
from app.utils.dataframe_utils import summarize_series
from app.utils.stats_utils import (
    categorical_distribution,
    categorical_js_distance,
    clamp,
    missing_rate,
    psi_from_counts,
    safe_float,
)


class CategoricalDriftDetector(BaseDriftDetector):
    def __init__(self, significance_level: float = 0.05):
        self.significance_level = significance_level
        self.scoring = SeverityScoringService()

    def detect(self, feature_name: str, train: pd.Series, current: pd.Series) -> FeatureDrift:
        train_clean = train.dropna().astype(str)
        current_clean = current.dropna().astype(str)
        categories, train_counts, current_counts = categorical_distribution(train_clean, current_clean)
        p_value = None
        if len(categories) > 1 and train_counts.sum() > 0 and current_counts.sum() > 0:
            contingency = [train_counts + 1e-6, current_counts + 1e-6]
            try:
                p_value = float(stats.chi2_contingency(contingency).pvalue)
            except ValueError:
                p_value = None

        js_distance = categorical_js_distance(train_clean, current_clean)
        psi = psi_from_counts(train_counts, current_counts) if len(categories) > 1 else 0.0
        train_categories = set(train_clean.unique())
        current_categories = set(current_clean.unique())
        new_categories = sorted(current_categories - train_categories)
        disappeared_categories = sorted(train_categories - current_categories)
        category_shift = 0.0
        denominator = max(len(train_categories.union(current_categories)), 1)
        category_shift = ((len(new_categories) + len(disappeared_categories)) / denominator) * 100

        train_missing = missing_rate(train)
        current_missing = missing_rate(current)
        score = self.scoring.feature_score(
            statistical_distance_score=clamp(js_distance * 100),
            p_value_score=self.scoring.p_value_score(p_value),
            missingness_drift_score=self.scoring.missingness_score(train_missing, current_missing),
            cardinality_or_category_shift_score=max(clamp(psi * 100), clamp(category_shift)),
        )
        label = self.scoring.label(score)
        drift_detected = (p_value is not None and p_value < self.significance_level) or score >= 50

        return FeatureDrift(
            feature_name=feature_name,
            feature_type=FeatureType.CATEGORICAL,
            drift_detected=drift_detected,
            severity_score=score,
            severity_label=label,
            statistical_test="chi_square",
            p_value=safe_float(p_value),
            distance_metric=safe_float(js_distance),
            train_missing_rate=train_missing,
            current_missing_rate=current_missing,
            train_summary=summarize_series(train, FeatureType.CATEGORICAL),
            current_summary=summarize_series(current, FeatureType.CATEGORICAL),
            details={
                "jensen_shannon_distance": safe_float(js_distance),
                "psi": safe_float(psi),
                "new_categories": new_categories[:50],
                "disappeared_categories": disappeared_categories[:50],
                "category_shift_score": safe_float(category_shift),
            },
        )
