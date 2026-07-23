from app.core.database import SessionLocal
from app.services.drift_analysis_service import DriftAnalysisService
from app.workers.celery_app import celery_app


@celery_app.task(name="app.workers.drift_tasks.run_drift_analysis")
def run_drift_analysis(drift_run_id: str, job_id: str, engine: str = "custom") -> None:
    db = SessionLocal()
    try:
        DriftAnalysisService(db).process_run(drift_run_id, job_id, engine=engine)
    finally:
        db.close()


def enqueue_drift_analysis(drift_run_id: str, job_id: str, engine: str = "custom") -> str:
    result = run_drift_analysis.delay(drift_run_id, job_id, engine)
    return str(result.id)
