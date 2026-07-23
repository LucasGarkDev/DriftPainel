import pandas as pd
from scipy import stats

from app.domain.entities import FeatureDrift
from app.domain.enums import FeatureType
from app.drift.detectors.base_detector import BaseDriftDetector
from app.drift.scoring.severity_scoring import SeverityScoringService
from app.utils.dataframe_utils import coerce_series, summarize_series
from app.utils.stats_utils import categorical_js_distance, clamp, missing_rate, safe_float


class DatetimeDriftDetector(BaseDriftDetector):
    def __init__(self, significance_level: float = 0.05):
        self.significance_level = significance_level
        self.scoring = SeverityScoringService()

    def detect(self, feature_name: str, train: pd.Series, current: pd.Series) -> FeatureDrift:
        train_dt = coerce_series(train, FeatureType.DATETIME)
        current_dt = coerce_series(current, FeatureType.DATETIME)
        train_clean = train_dt.dropna()
        current_clean = current_dt.dropna()
        p_value = None
        ks_statistic = 0.0
        mean_days_diff = 0.0
        interval_shift = 0.0

        if len(train_clean) >= 2 and len(current_clean) >= 2:
            train_seconds = train_clean.astype("int64") / 1_000_000_000
            current_seconds = current_clean.astype("int64") / 1_000_000_000
            ks_result = stats.ks_2samp(train_seconds, current_seconds)
            ks_statistic = float(ks_result.statistic)
            p_value = float(ks_result.pvalue)
            mean_days_diff = abs(float(current_seconds.mean() - train_seconds.mean())) / 86400
            train_interval = max(float(train_seconds.max() - train_seconds.min()) / 86400, 1.0)
            current_interval = max(float(current_seconds.max() - current_seconds.min()) / 86400, 1.0)
            interval_shift = abs(current_interval - train_interval) / max(train_interval, 1.0)

        train_month = (
            train_clean.dt.tz_convert(None).dt.to_period("M").astype(str)
            if len(train_clean)
            else pd.Series(dtype=str)
        )
        current_month = (
            current_clean.dt.tz_convert(None).dt.to_period("M").astype(str)
            if len(current_clean)
            else pd.Series(dtype=str)
        )
        month_distance = categorical_js_distance(train_month, current_month)
        train_missing = missing_rate(train_dt)
        current_missing = missing_rate(current_dt)
        score = self.scoring.feature_score(
            statistical_distance_score=max(clamp(ks_statistic * 100), clamp(month_distance * 100)),
            p_value_score=self.scoring.p_value_score(p_value),
            missingness_drift_score=self.scoring.missingness_score(train_missing, current_missing),
            cardinality_or_category_shift_score=max(clamp(mean_days_diff), clamp(interval_shift * 100)),
        )
        label = self.scoring.label(score)
        drift_detected = (p_value is not None and p_value < self.significance_level) or score >= 50

        return FeatureDrift(
            feature_name=feature_name,
            feature_type=FeatureType.DATETIME,
            drift_detected=drift_detected,
            severity_score=score,
            severity_label=label,
            statistical_test="datetime_ks",
            p_value=safe_float(p_value),
            distance_metric=safe_float(max(ks_statistic, month_distance)),
            train_missing_rate=train_missing,
            current_missing_rate=current_missing,
            train_summary=summarize_series(train, FeatureType.DATETIME),
            current_summary=summarize_series(current, FeatureType.DATETIME),
            details={
                "ks_statistic": safe_float(ks_statistic),
                "mean_days_diff": safe_float(mean_days_diff),
                "interval_shift": safe_float(interval_shift),
                "month_distribution_distance": safe_float(month_distance),
            },
        )
