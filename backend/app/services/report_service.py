import json

from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.domain.enums import ReportType
from app.reports.html_report import build_html_report
from app.reports.json_report import build_json_report
from app.reports.markdown_report import build_markdown_report
from app.repositories.alert_repository import AlertRepository
from app.repositories.dataset_repository import DatasetRepository
from app.repositories.drift_repository import DriftRepository
from app.repositories.project_repository import ProjectRepository
from app.repositories.report_repository import ReportRepository
from app.storage.object_storage import get_storage


class ReportService:
    def __init__(self, db: Session):
        self.db = db
        self.report_repo = ReportRepository(db)
        self.drift_repo = DriftRepository(db)
        self.dataset_repo = DatasetRepository(db)
        self.project_repo = ProjectRepository(db)
        self.alert_repo = AlertRepository(db)
        self.storage = get_storage()

    def generate_reports(self, drift_run_id: str):
        project, training_dataset, current_dataset, run, features, alerts = self._load_context(drift_run_id)
        payload = build_json_report(project, training_dataset, current_dataset, run, features, alerts)
        outputs = {
            ReportType.JSON.value: json.dumps(payload, ensure_ascii=False, indent=2, default=str),
            ReportType.MARKDOWN.value: build_markdown_report(
                project, training_dataset, current_dataset, run, features, alerts
            ),
            ReportType.HTML.value: build_html_report(project, training_dataset, current_dataset, run, features, alerts),
        }
        reports = []
        for report_type, content in outputs.items():
            key = f"projects/{run.project_id}/drift-runs/{run.id}/reports/report.{self._extension(report_type)}"
            content_type = "application/json" if report_type == "json" else f"text/{report_type}"
            self.storage.save_text(key, content, content_type=content_type)
            reports.append(
                self.report_repo.create(drift_run_id=run.id, report_type=report_type, storage_path=key)
            )
        return reports

    def get_report_content(self, drift_run_id: str, report_type: ReportType | str):
        report_type_value = ReportType(report_type).value
        report = self.report_repo.get_by_run_and_type(drift_run_id, report_type_value)
        if report is None:
            raise NotFoundError("REPORT_NOT_FOUND", "Relatorio nao encontrado.")
        content = self.storage.read_text(report.storage_path)
        if report_type_value == ReportType.JSON.value:
            return json.loads(content)
        return content

    def _load_context(self, drift_run_id: str):
        run = self.drift_repo.get_run(drift_run_id)
        if run is None:
            raise NotFoundError("DRIFT_RUN_NOT_FOUND", "Drift run nao encontrada.")
        project = self.project_repo.get(run.project_id)
        training_dataset = self.dataset_repo.get(run.training_dataset_version_id)
        current_dataset = self.dataset_repo.get(run.current_dataset_version_id)
        if project is None or training_dataset is None or current_dataset is None:
            raise NotFoundError("DRIFT_RUN_NOT_FOUND", "Contexto da drift run nao encontrado.")
        features = self.drift_repo.ranking(run.id)
        alerts = self.alert_repo.list_by_run(run.id)
        return project, training_dataset, current_dataset, run, features, alerts

    def _extension(self, report_type: str) -> str:
        return "md" if report_type == "markdown" else report_type
