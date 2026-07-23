from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.report_model import DriftReport


class ReportRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, **values) -> DriftReport:
        report = DriftReport(**values)
        self.db.add(report)
        self.db.commit()
        self.db.refresh(report)
        return report

    def get_by_run_and_type(self, drift_run_id: str, report_type: str) -> DriftReport | None:
        stmt = select(DriftReport).where(
            DriftReport.drift_run_id == drift_run_id,
            DriftReport.report_type == report_type,
        )
        return self.db.scalars(stmt).first()

    def list_by_run(self, drift_run_id: str) -> list[DriftReport]:
        stmt = select(DriftReport).where(DriftReport.drift_run_id == drift_run_id).order_by(DriftReport.created_at)
        return list(self.db.scalars(stmt))
