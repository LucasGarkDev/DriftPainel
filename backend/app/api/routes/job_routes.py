from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.job_schema import AnalysisJobRead
from app.services.job_service import JobService

router = APIRouter(prefix="/api/jobs", tags=["jobs"])


@router.get("/{job_id}/status", response_model=AnalysisJobRead)
def get_job_status(job_id: str, db: Session = Depends(get_db)):
    return JobService(db).get_job(job_id)
