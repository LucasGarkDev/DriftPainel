from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.drift.scoring.alert_decision import AlertDecisionService
from app.repositories.alert_repository import AlertRepository


class AlertService:
    def __init__(self, db: Session):
        self.repo = AlertRepository(db)
        self.decision_service = AlertDecisionService()

    def create_for_decision(self, drift_run_id: str, decision: str):
        severity = self.decision_service.severity_for_decision(decision)
        message, recommendation = self.decision_service.message_for_decision(decision)
        return self.repo.create(
            drift_run_id=drift_run_id,
            alert_type="drift_decision",
            severity=severity.value,
            message=message,
            recommendation=recommendation,
        )

    def list_project_alerts(self, project_id: str):
        return self.repo.list_by_project(project_id)

    def list_run_alerts(self, drift_run_id: str):
        return self.repo.list_by_run(drift_run_id)

    def acknowledge(self, alert_id: str):
        alert = self.repo.get(alert_id)
        if alert is None:
            raise NotFoundError("ALERT_NOT_FOUND", "Alerta nao encontrado.")
        return self.repo.acknowledge(alert)
