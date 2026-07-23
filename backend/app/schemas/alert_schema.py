from datetime import datetime

from pydantic import BaseModel, ConfigDict


class DriftAlertRead(BaseModel):
    id: str
    drift_run_id: str
    alert_type: str
    severity: str
    message: str
    recommendation: str
    acknowledged_at: datetime | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
