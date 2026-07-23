"""initial schema

Revision ID: 0001_initial_schema
Revises:
Create Date: 2026-07-20 00:00:00
"""

from alembic import op
import sqlalchemy as sa

revision = "0001_initial_schema"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "projects",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("name", sa.String(length=200), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index("ix_projects_name", "projects", ["name"])

    op.create_table(
        "dataset_versions",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("project_id", sa.String(length=36), sa.ForeignKey("projects.id"), nullable=False),
        sa.Column("dataset_role", sa.String(length=32), nullable=False),
        sa.Column("filename", sa.String(length=255), nullable=False),
        sa.Column("storage_path", sa.String(length=500), nullable=False),
        sa.Column("parquet_path", sa.String(length=500), nullable=True),
        sa.Column("row_count", sa.Integer(), nullable=False),
        sa.Column("column_count", sa.Integer(), nullable=False),
        sa.Column("schema_json", sa.JSON(), nullable=False),
        sa.Column("profile_json", sa.JSON(), nullable=False),
        sa.Column("file_hash", sa.String(length=128), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index("ix_dataset_versions_project_id", "dataset_versions", ["project_id"])
    op.create_index("ix_dataset_versions_dataset_role", "dataset_versions", ["dataset_role"])
    op.create_index("ix_dataset_versions_file_hash", "dataset_versions", ["file_hash"])

    op.create_table(
        "uploaded_files",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("project_id", sa.String(length=36), sa.ForeignKey("projects.id"), nullable=False),
        sa.Column("original_filename", sa.String(length=255), nullable=False),
        sa.Column("storage_path", sa.String(length=500), nullable=False),
        sa.Column("file_hash", sa.String(length=128), nullable=False),
        sa.Column("content_type", sa.String(length=100), nullable=False),
        sa.Column("size_bytes", sa.Integer(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index("ix_uploaded_files_project_id", "uploaded_files", ["project_id"])
    op.create_index("ix_uploaded_files_file_hash", "uploaded_files", ["file_hash"])

    op.create_table(
        "drift_runs",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("project_id", sa.String(length=36), sa.ForeignKey("projects.id"), nullable=False),
        sa.Column("training_dataset_version_id", sa.String(length=36), sa.ForeignKey("dataset_versions.id"), nullable=False),
        sa.Column("current_dataset_version_id", sa.String(length=36), sa.ForeignKey("dataset_versions.id"), nullable=False),
        sa.Column("status", sa.String(length=32), nullable=False),
        sa.Column("overall_drift_score", sa.Float(), nullable=True),
        sa.Column("decision", sa.String(length=32), nullable=True),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("finished_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("error_message", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index("ix_drift_runs_project_id", "drift_runs", ["project_id"])
    op.create_index("ix_drift_runs_status", "drift_runs", ["status"])

    op.create_table(
        "feature_drift_results",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("drift_run_id", sa.String(length=36), sa.ForeignKey("drift_runs.id"), nullable=False),
        sa.Column("feature_name", sa.String(length=255), nullable=False),
        sa.Column("feature_type", sa.String(length=32), nullable=False),
        sa.Column("drift_detected", sa.Boolean(), nullable=False),
        sa.Column("severity_score", sa.Float(), nullable=False),
        sa.Column("severity_label", sa.String(length=32), nullable=False),
        sa.Column("statistical_test", sa.String(length=100), nullable=False),
        sa.Column("p_value", sa.Float(), nullable=True),
        sa.Column("distance_metric", sa.Float(), nullable=True),
        sa.Column("train_missing_rate", sa.Float(), nullable=False),
        sa.Column("current_missing_rate", sa.Float(), nullable=False),
        sa.Column("train_summary_json", sa.JSON(), nullable=False),
        sa.Column("current_summary_json", sa.JSON(), nullable=False),
        sa.Column("details_json", sa.JSON(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index("ix_feature_drift_results_drift_run_id", "feature_drift_results", ["drift_run_id"])
    op.create_index("ix_feature_drift_results_feature_name", "feature_drift_results", ["feature_name"])

    op.create_table(
        "drift_alerts",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("drift_run_id", sa.String(length=36), sa.ForeignKey("drift_runs.id"), nullable=False),
        sa.Column("alert_type", sa.String(length=64), nullable=False),
        sa.Column("severity", sa.String(length=32), nullable=False),
        sa.Column("message", sa.Text(), nullable=False),
        sa.Column("recommendation", sa.Text(), nullable=False),
        sa.Column("acknowledged_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index("ix_drift_alerts_drift_run_id", "drift_alerts", ["drift_run_id"])
    op.create_index("ix_drift_alerts_severity", "drift_alerts", ["severity"])

    op.create_table(
        "drift_reports",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("drift_run_id", sa.String(length=36), sa.ForeignKey("drift_runs.id"), nullable=False),
        sa.Column("report_type", sa.String(length=32), nullable=False),
        sa.Column("storage_path", sa.String(length=500), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index("ix_drift_reports_drift_run_id", "drift_reports", ["drift_run_id"])

    op.create_table(
        "analysis_jobs",
        sa.Column("id", sa.String(length=36), primary_key=True),
        sa.Column("drift_run_id", sa.String(length=36), sa.ForeignKey("drift_runs.id"), nullable=False),
        sa.Column("celery_task_id", sa.String(length=255), nullable=True),
        sa.Column("status", sa.String(length=32), nullable=False),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("finished_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("error_message", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
    )
    op.create_index("ix_analysis_jobs_drift_run_id", "analysis_jobs", ["drift_run_id"])
    op.create_index("ix_analysis_jobs_status", "analysis_jobs", ["status"])


def downgrade() -> None:
    op.drop_table("analysis_jobs")
    op.drop_table("drift_reports")
    op.drop_table("drift_alerts")
    op.drop_table("feature_drift_results")
    op.drop_table("drift_runs")
    op.drop_table("uploaded_files")
    op.drop_table("dataset_versions")
    op.drop_table("projects")
