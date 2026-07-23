from datetime import datetime

from pydantic import BaseModel, ConfigDict


class AnalysisJobRead(BaseModel):
    id: str
    drift_run_id: str
    celery_task_id: str | None
    status: str
    started_at: datetime | None
    finished_at: datetime | None
    error_message: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
