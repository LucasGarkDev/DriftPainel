from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.repositories.job_repository import JobRepository


class JobService:
    def __init__(self, db: Session):
        self.repo = JobRepository(db)

    def get_job(self, job_id: str):
        job = self.repo.get(job_id)
        if job is None:
            raise NotFoundError("JOB_NOT_FOUND", "Job nao encontrado.")
        return job
