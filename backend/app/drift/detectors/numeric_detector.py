import pandas as pd
from scipy import stats

from app.domain.entities import FeatureDrift
from app.domain.enums import FeatureType
from app.drift.detectors.base_detector import BaseDriftDetector
from app.drift.scoring.severity_scoring import SeverityScoringService
from app.utils.dataframe_utils import coerce_series, summarize_series
from app.utils.stats_utils import clamp, missing_rate, population_psi, relative_diff, safe_float


class NumericDriftDetector(BaseDriftDetector):
    def __init__(self, significance_level: float = 0.05):
        self.significance_level = significance_level
        self.scoring = SeverityScoringService()

    def detect(self, feature_name: str, train: pd.Series, current: pd.Series) -> FeatureDrift:
        train_numeric = coerce_series(train, FeatureType.NUMERIC)
        current_numeric = coerce_series(current, FeatureType.NUMERIC)
        train_clean = train_numeric.dropna().astype(float)
        current_clean = current_numeric.dropna().astype(float)

        p_value = None
        wasserstein = 0.0
        ks_statistic = 0.0
        if len(train_clean) >= 2 and len(current_clean) >= 2:
            ks_result = stats.ks_2samp(train_clean, current_clean)
            ks_statistic = float(ks_result.statistic)
            p_value = float(ks_result.pvalue)
            wasserstein = float(stats.wasserstein_distance(train_clean, current_clean))

        train_mean = float(train_clean.mean()) if not train_clean.empty else 0.0
        current_mean = float(current_clean.mean()) if not current_clean.empty else 0.0
        train_std = float(train_clean.std(ddof=0)) if not train_clean.empty else 0.0
        current_std = float(current_clean.std(ddof=0)) if not current_clean.empty else 0.0
        scale = max(train_std, abs(train_mean), 1e-6)
        wasserstein_score = clamp((wasserstein / scale) * 100)
        ks_score = clamp(ks_statistic * 100)
        mean_score = clamp(relative_diff(train_mean, current_mean) * 100)
        std_score = clamp(relative_diff(train_std, current_std) * 100)
        psi = population_psi(train_clean, current_clean)
        psi_score = clamp(psi * 100)

        train_missing = missing_rate(train_numeric)
        current_missing = missing_rate(current_numeric)
        score = self.scoring.feature_score(
            statistical_distance_score=max(wasserstein_score, ks_score),
            p_value_score=self.scoring.p_value_score(p_value),
            missingness_drift_score=self.scoring.missingness_score(train_missing, current_missing),
            cardinality_or_category_shift_score=max(mean_score, std_score, psi_score),
        )
        label = self.scoring.label(score)
        drift_detected = (p_value is not None and p_value < self.significance_level) or score >= 50

        return FeatureDrift(
            feature_name=feature_name,
            feature_type=FeatureType.NUMERIC,
            drift_detected=drift_detected,
            severity_score=score,
            severity_label=label,
            statistical_test="kolmogorov_smirnov",
            p_value=safe_float(p_value),
            distance_metric=safe_float(wasserstein),
            train_missing_rate=train_missing,
            current_missing_rate=current_missing,
            train_summary=summarize_series(train, FeatureType.NUMERIC),
            current_summary=summarize_series(current, FeatureType.NUMERIC),
            details={
                "ks_statistic": safe_float(ks_statistic),
                "wasserstein_distance": safe_float(wasserstein),
                "relative_mean_diff": safe_float(relative_diff(train_mean, current_mean)),
                "relative_std_diff": safe_float(relative_diff(train_std, current_std)),
                "psi": safe_float(psi),
            },
        )
