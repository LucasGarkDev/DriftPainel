from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.alert_model import DriftAlert
from app.models.drift_model import DriftRun


class AlertRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, **values) -> DriftAlert:
        alert = DriftAlert(**values)
        self.db.add(alert)
        self.db.commit()
        self.db.refresh(alert)
        return alert

    def get(self, alert_id: str) -> DriftAlert | None:
        return self.db.get(DriftAlert, alert_id)

    def list_by_project(self, project_id: str) -> list[DriftAlert]:
        stmt = (
            select(DriftAlert)
            .join(DriftRun, DriftRun.id == DriftAlert.drift_run_id)
            .where(DriftRun.project_id == project_id)
            .order_by(DriftAlert.created_at.desc())
        )
        return list(self.db.scalars(stmt))

    def list_by_run(self, drift_run_id: str) -> list[DriftAlert]:
        stmt = select(DriftAlert).where(DriftAlert.drift_run_id == drift_run_id).order_by(DriftAlert.created_at)
        return list(self.db.scalars(stmt))

    def acknowledge(self, alert: DriftAlert) -> DriftAlert:
        alert.acknowledged_at = datetime.now(timezone.utc)
        self.db.add(alert)
        self.db.commit()
        self.db.refresh(alert)
        return alert
