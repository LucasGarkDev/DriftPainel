from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict


class DriftRunCreate(BaseModel):
    training_dataset_version_id: str
    current_dataset_version_id: str
    engine: str = "custom"


class DriftRunCreated(BaseModel):
    drift_run_id: str
    job_id: str
    status: str


class DriftRunRead(BaseModel):
    id: str
    project_id: str
    training_dataset_version_id: str
    current_dataset_version_id: str
    status: str
    overall_drift_score: float | None
    decision: str | None
    started_at: datetime | None
    finished_at: datetime | None
    error_message: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class FeatureDriftResultRead(BaseModel):
    id: str
    drift_run_id: str
    feature_name: str
    feature_type: str
    drift_detected: bool
    severity_score: float
    severity_label: str
    statistical_test: str
    p_value: float | None
    distance_metric: float | None
    train_missing_rate: float
    current_missing_rate: float
    train_summary_json: dict[str, Any]
    current_summary_json: dict[str, Any]
    details_json: dict[str, Any]
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class DriftDecisionRead(BaseModel):
    drift_run_id: str
    overall_drift_score: float | None
    decision: str | None
    status: str
