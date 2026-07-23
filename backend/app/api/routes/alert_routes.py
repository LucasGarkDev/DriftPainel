from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.alert_schema import DriftAlertRead
from app.services.alert_service import AlertService

router = APIRouter(prefix="/api", tags=["alerts"])


@router.get("/projects/{project_id}/alerts", response_model=list[DriftAlertRead])
def list_project_alerts(project_id: str, db: Session = Depends(get_db)):
    return AlertService(db).list_project_alerts(project_id)


@router.post("/alerts/{alert_id}/acknowledge", response_model=DriftAlertRead)
def acknowledge_alert(alert_id: str, db: Session = Depends(get_db)):
    return AlertService(db).acknowledge(alert_id)
