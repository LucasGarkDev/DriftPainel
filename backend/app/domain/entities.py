from dataclasses import dataclass, field
from typing import Any

from app.domain.enums import DriftDecision, FeatureType, SeverityLabel


@dataclass(slots=True)
class FeatureDrift:
    feature_name: str
    feature_type: FeatureType
    drift_detected: bool
    severity_score: float
    severity_label: SeverityLabel
    statistical_test: str
    p_value: float | None
    distance_metric: float | None
    train_missing_rate: float
    current_missing_rate: float
    train_summary: dict[str, Any] = field(default_factory=dict)
    current_summary: dict[str, Any] = field(default_factory=dict)
    details: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class DriftAnalysisResult:
    overall_drift_score: float
    decision: DriftDecision
    features: list[FeatureDrift]
    schema_warnings: list[dict[str, Any]] = field(default_factory=list)
