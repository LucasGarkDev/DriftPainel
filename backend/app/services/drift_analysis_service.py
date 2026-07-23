from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.exceptions import AppError, NotFoundError
from app.domain.entities import FeatureDrift
from app.domain.enums import DatasetRole, DriftRunStatus
from app.drift.pipeline.drift_pipeline import DriftAnalysisPipeline
from app.repositories.dataset_repository import DatasetRepository
from app.repositories.drift_repository import DriftRepository
from app.repositories.job_repository import JobRepository
from app.repositories.project_repository import ProjectRepository
from app.services.alert_service import AlertService
from app.services.dataset_service import DatasetService
from app.services.report_service import ReportService


class DriftAnalysisService:
    def __init__(self, db: Session):
        self.db = db
        self.settings = get_settings()
        self.project_repo = ProjectRepository(db)
        self.dataset_repo = DatasetRepository(db)
        self.drift_repo = DriftRepository(db)
        self.job_repo = JobRepository(db)

    def create_drift_run(
        self,
        project_id: str,
        training_dataset_version_id: str,
        current_dataset_version_id: str,
        engine: str = "custom",
    ):
        project = self.project_repo.get(project_id)
        if project is None:
            raise NotFoundError("PROJECT_NOT_FOUND", "Projeto nao encontrado.")
        training_dataset = self.dataset_repo.get(training_dataset_version_id)
        current_dataset = self.dataset_repo.get(current_dataset_version_id)
        if training_dataset is None or current_dataset is None:
            raise NotFoundError("DATASET_NOT_FOUND", "Dataset de treino ou atual nao encontrado.")
        if training_dataset.project_id != project_id or current_dataset.project_id != project_id:
            raise AppError("INVALID_DATASET", "Datasets precisam pertencer ao projeto informado.")
        if training_dataset.dataset_role != DatasetRole.TRAINING.value:
            raise AppError("INVALID_DATASET", "O dataset de treino informado nao possui role training.")
        if current_dataset.dataset_role != DatasetRole.CURRENT.value:
            raise AppError("INVALID_DATASET", "O dataset atual informado nao possui role current.")

        run = self.drift_repo.create_run(
            project_id=project_id,
            training_dataset_version_id=training_dataset_version_id,
            current_dataset_version_id=current_dataset_version_id,
            status=DriftRunStatus.PENDING.value,
        )
        job = self.job_repo.create(drift_run_id=run.id, celery_task_id=None, status=DriftRunStatus.PENDING.value)

        from app.workers.drift_tasks import enqueue_drift_analysis

        task_id = enqueue_drift_analysis(run.id, job.id, engine)
        self.job_repo.update(job, celery_task_id=task_id)
        return run, job

    def list_project_runs(self, project_id: str):
        if self.project_repo.get(project_id) is None:
            raise NotFoundError("PROJECT_NOT_FOUND", "Projeto nao encontrado.")
        return self.drift_repo.list_runs_by_project(project_id)

    def get_run(self, drift_run_id: str):
        self.db.expire_all()
        run = self.drift_repo.get_run(drift_run_id)
        if run is None:
            raise NotFoundError("DRIFT_RUN_NOT_FOUND", "Drift run nao encontrada.")
        return run

    def get_features(self, drift_run_id: str):
        self.get_run(drift_run_id)
        return self.drift_repo.list_features(drift_run_id)

    def get_ranking(self, drift_run_id: str):
        self.get_run(drift_run_id)
        return self.drift_repo.ranking(drift_run_id)

    def get_decision(self, drift_run_id: str) -> dict:
        run = self.get_run(drift_run_id)
        return {
            "drift_run_id": run.id,
            "overall_drift_score": run.overall_drift_score,
            "decision": run.decision,
            "status": run.status,
        }

    def process_run(self, drift_run_id: str, job_id: str, engine: str = "custom") -> None:
        run = self.get_run(drift_run_id)
        job = self.job_repo.get(job_id)
        if job is None:
            raise NotFoundError("JOB_NOT_FOUND", "Job nao encontrado.")
        try:
            self.drift_repo.mark_started(run)
            self.job_repo.mark_started(job)
            dataset_service = DatasetService(self.db)
            training_df = dataset_service.load_dataframe(run.training_dataset_version_id)
            current_df = dataset_service.load_dataframe(run.current_dataset_version_id)
            result = DriftAnalysisPipeline().run(training_df, current_df, engine=engine)
            self.drift_repo.save_feature_results(
                drift_run_id=run.id,
                rows=[self._feature_to_row(feature) for feature in result.features],
            )
            self.drift_repo.update_run(
                run,
                status=DriftRunStatus.SUCCESS.value,
                overall_drift_score=result.overall_drift_score,
                decision=result.decision.value,
                finished_at=datetime.now(timezone.utc),
                error_message=None,
            )
            AlertService(self.db).create_for_decision(run.id, result.decision.value)
            ReportService(self.db).generate_reports(run.id)
            self.job_repo.mark_success(job)
        except Exception as exc:
            message = str(exc)
            self.drift_repo.update_run(
                run,
                status=DriftRunStatus.FAILED.value,
                finished_at=datetime.now(timezone.utc),
                error_message=message,
            )
            self.job_repo.mark_failed(job, message)
            raise

    def _feature_to_row(self, feature: FeatureDrift) -> dict:
        return {
            "feature_name": feature.feature_name,
            "feature_type": feature.feature_type.value,
            "drift_detected": feature.drift_detected,
            "severity_score": feature.severity_score,
            "severity_label": feature.severity_label.value,
            "statistical_test": feature.statistical_test,
            "p_value": feature.p_value,
            "distance_metric": feature.distance_metric,
            "train_missing_rate": feature.train_missing_rate,
            "current_missing_rate": feature.current_missing_rate,
            "train_summary_json": feature.train_summary,
            "current_summary_json": feature.current_summary,
            "details_json": feature.details,
        }
