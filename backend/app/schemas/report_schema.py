from datetime import datetime

from pydantic import BaseModel, ConfigDict


class DriftReportRead(BaseModel):
    id: str
    drift_run_id: str
    report_type: str
    storage_path: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ReportContent(BaseModel):
    drift_run_id: str
    report_type: str
    content: str | dict
