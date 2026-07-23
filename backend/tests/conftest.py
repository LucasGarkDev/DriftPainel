import os
import asyncio
from io import BytesIO

import pytest
from fastapi.testclient import TestClient
from starlette.datastructures import UploadFile

os.environ["DATABASE_URL"] = "sqlite:///./test_driftpainel.sqlite3"
os.environ["STORAGE_BACKEND"] = "local"
os.environ["LOCAL_STORAGE_ROOT"] = "./test_storage"
os.environ["CELERY_TASK_ALWAYS_EAGER"] = "true"

from app.core.config import get_settings

get_settings.cache_clear()

from app.core.database import Base, engine
from app.main import app
from app.core.database import SessionLocal
from app.domain.enums import DatasetRole
from app.repositories.project_repository import ProjectRepository
from app.services.dataset_service import DatasetService


@pytest.fixture(autouse=True)
def clean_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield


@pytest.fixture
def client():
    return TestClient(app)


def csv_file(content: str, filename: str = "dataset.csv") -> tuple[str, BytesIO, str]:
    return (filename, BytesIO(content.encode("utf-8")), "text/csv")


@pytest.fixture
def project():
    db = SessionLocal()
    try:
        created = ProjectRepository(db).create("Modelo churn", "monitoramento")
        return {"id": created.id, "name": created.name, "description": created.description}
    finally:
        db.close()


@pytest.fixture
def uploaded_pair(client, project):
    training = "age,income,churn,city,event_date\n20,1000,0,A,2024-01-01\n22,1200,0,A,2024-01-02\n24,1300,1,B,2024-01-03\n"
    current = "age,income,churn,city,event_date\n40,3000,1,C,2024-04-01\n42,3200,1,C,2024-04-02\n45,3400,1,D,2024-04-03\n"
    db = SessionLocal()
    try:
        service = DatasetService(db)
        train = asyncio.run(
            service.upload_dataset(
                project["id"],
                UploadFile(filename="train.csv", file=BytesIO(training.encode("utf-8"))),
                DatasetRole.TRAINING,
            )
        )
        current_dataset = asyncio.run(
            service.upload_dataset(
                project["id"],
                UploadFile(filename="current.csv", file=BytesIO(current.encode("utf-8"))),
                DatasetRole.CURRENT,
            )
        )
        return {"id": train.id}, {"id": current_dataset.id}
    finally:
        db.close()
