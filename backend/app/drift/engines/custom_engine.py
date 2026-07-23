import pandas as pd

from app.core.config import get_settings
from app.domain.entities import DriftAnalysisResult, FeatureDrift
from app.domain.enums import FeatureType, SeverityLabel
from app.drift.detectors.detector_factory import DetectorFactory
from app.drift.engines.base_engine import BaseDriftEngine
from app.drift.scoring.severity_scoring import SeverityScoringService
from app.utils.dataframe_utils import infer_feature_type, summarize_series


class CustomDriftEngine(BaseDriftEngine):
    version = "custom-1.0"

    def __init__(self, significance_level: float | None = None):
        settings = get_settings()
        self.significance_level = significance_level or settings.default_significance_level
        self.detector_factory = DetectorFactory(self.significance_level)
        self.scoring = SeverityScoringService()

    def analyze(self, training_df: pd.DataFrame, current_df: pd.DataFrame) -> DriftAnalysisResult:
        features: list[FeatureDrift] = []
        schema_warnings: list[dict] = []
        train_columns = set(training_df.columns)
        current_columns = set(current_df.columns)

        for column in sorted(train_columns - current_columns):
            warning = {"type": "missing_column", "feature_name": str(column)}
            schema_warnings.append(warning)
            features.append(self._schema_feature(str(column), "missing_column", 85.0, training_df[column], None))

        for column in sorted(current_columns - train_columns):
            warning = {"type": "new_column", "feature_name": str(column)}
            schema_warnings.append(warning)
            features.append(self._schema_feature(str(column), "new_column", 35.0, None, current_df[column]))

        for column in [column for column in training_df.columns if column in current_columns]:
            train_series = training_df[column]
            current_series = current_df[column]
            train_type = infer_feature_type(train_series)
            current_type = infer_feature_type(current_series)
            feature_type = train_type if train_type != FeatureType.UNKNOWN else current_type
            detector = self.detector_factory.get_detector(feature_type)
            feature_result = detector.detect(str(column), train_series, current_series)
            if train_type != current_type and FeatureType.UNKNOWN not in {train_type, current_type}:
                schema_warnings.append(
                    {
                        "type": "type_mismatch",
                        "feature_name": str(column),
                        "training_type": train_type.value,
                        "current_type": current_type.value,
                    }
                )
                feature_result.details["schema_mismatch"] = {
                    "training_type": train_type.value,
                    "current_type": current_type.value,
                }
                feature_result.severity_score = max(feature_result.severity_score, 55.0)
                feature_result.severity_label = self.scoring.label(feature_result.severity_score)
                feature_result.drift_detected = True
            features.append(feature_result)

        overall_score = self.scoring.overall_score(features)
        decision = self.scoring.decision(overall_score, features)
        return DriftAnalysisResult(
            overall_drift_score=overall_score,
            decision=decision,
            features=features,
            schema_warnings=schema_warnings,
        )

    def _schema_feature(
        self,
        feature_name: str,
        warning_type: str,
        score: float,
        train_series: pd.Series | None,
        current_series: pd.Series | None,
    ) -> FeatureDrift:
        label = self.scoring.label(score)
        return FeatureDrift(
            feature_name=feature_name,
            feature_type=FeatureType.UNKNOWN,
            drift_detected=score >= 50,
            severity_score=score,
            severity_label=label,
            statistical_test="schema_check",
            p_value=None,
            distance_metric=None,
            train_missing_rate=1.0 if train_series is None else float(train_series.isna().mean()),
            current_missing_rate=1.0 if current_series is None else float(current_series.isna().mean()),
            train_summary={} if train_series is None else summarize_series(train_series, infer_feature_type(train_series)),
            current_summary={}
            if current_series is None
            else summarize_series(current_series, infer_feature_type(current_series)),
            details={"schema_warning": warning_type},
        )
