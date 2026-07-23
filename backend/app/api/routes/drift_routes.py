from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.drift_schema import (
    DriftDecisionRead,
    DriftRunCreate,
    DriftRunCreated,
    DriftRunRead,
    FeatureDriftResultRead,
)
from app.services.drift_analysis_service import DriftAnalysisService

router = APIRouter(prefix="/api", tags=["drift"])


@router.post(
    "/projects/{project_id}/drift-runs",
    response_model=DriftRunCreated,
    status_code=status.HTTP_201_CREATED,
)
def create_drift_run(project_id: str, payload: DriftRunCreate, db: Session = Depends(get_db)):
    run, job = DriftAnalysisService(db).create_drift_run(
        project_id=project_id,
        training_dataset_version_id=payload.training_dataset_version_id,
        current_dataset_version_id=payload.current_dataset_version_id,
        engine=payload.engine,
    )
    return {"drift_run_id": run.id, "job_id": job.id, "status": run.status}


@router.get("/projects/{project_id}/drift-runs", response_model=list[DriftRunRead])
def list_project_drift_runs(project_id: str, db: Session = Depends(get_db)):
    return DriftAnalysisService(db).list_project_runs(project_id)


@router.get("/drift-runs/{drift_run_id}", response_model=DriftRunRead)
def get_drift_run(drift_run_id: str, db: Session = Depends(get_db)):
    return DriftAnalysisService(db).get_run(drift_run_id)


@router.get("/drift-runs/{drift_run_id}/features", response_model=list[FeatureDriftResultRead])
def get_drift_features(drift_run_id: str, db: Session = Depends(get_db)):
    return DriftAnalysisService(db).get_features(drift_run_id)


@router.get("/drift-runs/{drift_run_id}/ranking", response_model=list[FeatureDriftResultRead])
def get_drift_ranking(drift_run_id: str, db: Session = Depends(get_db)):
    return DriftAnalysisService(db).get_ranking(drift_run_id)


@router.get("/drift-runs/{drift_run_id}/decision", response_model=DriftDecisionRead)
def get_drift_decision(drift_run_id: str, db: Session = Depends(get_db)):
    return DriftAnalysisService(db).get_decision(drift_run_id)
