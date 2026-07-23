from datetime import datetime, timezone
from uuid import uuid4

from sqlalchemy import Boolean, DateTime, Float, ForeignKey, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


def uuid_str() -> str:
    return str(uuid4())


class DriftRun(Base):
    __tablename__ = "drift_runs"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=uuid_str)
    project_id: Mapped[str] = mapped_column(String(36), ForeignKey("projects.id"), nullable=False, index=True)
    training_dataset_version_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("dataset_versions.id"), nullable=False
    )
    current_dataset_version_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("dataset_versions.id"), nullable=False
    )
    status: Mapped[str] = mapped_column(String(32), nullable=False, index=True)
    overall_drift_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    decision: Mapped[str | None] = mapped_column(String(32), nullable=True)
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, nullable=False)

    project = relationship("Project", back_populates="drift_runs")
    feature_results = relationship(
        "FeatureDriftResult", back_populates="drift_run", cascade="all, delete-orphan"
    )
    alerts = relationship("DriftAlert", back_populates="drift_run", cascade="all, delete-orphan")
    reports = relationship("DriftReport", back_populates="drift_run", cascade="all, delete-orphan")
    jobs = relationship("AnalysisJob", back_populates="drift_run", cascade="all, delete-orphan")


class FeatureDriftResult(Base):
    __tablename__ = "feature_drift_results"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=uuid_str)
    drift_run_id: Mapped[str] = mapped_column(String(36), ForeignKey("drift_runs.id"), nullable=False, index=True)
    feature_name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    feature_type: Mapped[str] = mapped_column(String(32), nullable=False)
    drift_detected: Mapped[bool] = mapped_column(Boolean, nullable=False)
    severity_score: Mapped[float] = mapped_column(Float, nullable=False)
    severity_label: Mapped[str] = mapped_column(String(32), nullable=False)
    statistical_test: Mapped[str] = mapped_column(String(100), nullable=False)
    p_value: Mapped[float | None] = mapped_column(Float, nullable=True)
    distance_metric: Mapped[float | None] = mapped_column(Float, nullable=True)
    train_missing_rate: Mapped[float] = mapped_column(Float, nullable=False)
    current_missing_rate: Mapped[float] = mapped_column(Float, nullable=False)
    train_summary_json: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)
    current_summary_json: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)
    details_json: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow, nullable=False)

    drift_run = relationship("DriftRun", back_populates="feature_results")
