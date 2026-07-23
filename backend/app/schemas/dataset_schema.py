from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict


class DatasetVersionRead(BaseModel):
    id: str
    project_id: str
    dataset_role: str
    filename: str
    row_count: int
    column_count: int
    schema_json: dict[str, Any]
    profile_json: dict[str, Any]
    file_hash: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class DatasetProfileRead(BaseModel):
    dataset_version_id: str
    profile: dict[str, Any]
    schema_: dict[str, Any]


class UploadedFileRead(BaseModel):
    id: str
    project_id: str
    original_filename: str
    file_hash: str
    content_type: str
    size_bytes: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
