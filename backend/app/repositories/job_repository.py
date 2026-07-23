from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models.job_model import AnalysisJob


class JobRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, **values) -> AnalysisJob:
        job = AnalysisJob(**values)
        self.db.add(job)
        self.db.commit()
        self.db.refresh(job)
        return job

    def get(self, job_id: str) -> AnalysisJob | None:
        return self.db.get(AnalysisJob, job_id)

    def update(self, job: AnalysisJob, **values) -> AnalysisJob:
        for key, value in values.items():
            setattr(job, key, value)
        self.db.add(job)
        self.db.commit()
        self.db.refresh(job)
        return job

    def mark_started(self, job: AnalysisJob) -> AnalysisJob:
        return self.update(job, status="running", started_at=datetime.now(timezone.utc), error_message=None)

    def mark_success(self, job: AnalysisJob) -> AnalysisJob:
        return self.update(job, status="success", finished_at=datetime.now(timezone.utc), error_message=None)

    def mark_failed(self, job: AnalysisJob, error_message: str) -> AnalysisJob:
        return self.update(
            job,
            status="failed",
            finished_at=datetime.now(timezone.utc),
            error_message=error_message,
        )
