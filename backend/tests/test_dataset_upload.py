import asyncio
from io import BytesIO

import pytest
from starlette.datastructures import UploadFile

from app.core.database import SessionLocal
from app.core.exceptions import AppError
from app.domain.enums import DatasetRole
from app.services.dataset_service import DatasetService


def test_upload_valid_csv_generates_profile(project):
    db = SessionLocal()
    try:
        dataset = asyncio.run(
            DatasetService(db).upload_dataset(
                project["id"],
                UploadFile(filename="train.csv", file=BytesIO(b"age,city\n10,A\n20,B\n")),
                DatasetRole.TRAINING,
            )
        )
    finally:
        db.close()
    assert dataset.row_count == 2
    assert dataset.profile_json["column_profiles"]["age"]["feature_type"] == "numeric"


def test_reject_invalid_extension(project):
    db = SessionLocal()
    with pytest.raises(AppError) as exc_info:
        asyncio.run(
            DatasetService(db).upload_dataset(
                project["id"],
                UploadFile(filename="dataset.exe", file=BytesIO(b"bad")),
                DatasetRole.TRAINING,
            )
    )
    db.close()
    assert exc_info.value.code == "UNSUPPORTED_FILE_TYPE"
