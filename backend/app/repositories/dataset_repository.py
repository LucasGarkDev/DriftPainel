from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.dataset_model import DatasetVersion, UploadedFile


class DatasetRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_dataset_version(self, **values) -> DatasetVersion:
        dataset = DatasetVersion(**values)
        self.db.add(dataset)
        self.db.commit()
        self.db.refresh(dataset)
        return dataset

    def create_uploaded_file(self, **values) -> UploadedFile:
        uploaded = UploadedFile(**values)
        self.db.add(uploaded)
        self.db.commit()
        self.db.refresh(uploaded)
        return uploaded

    def get(self, dataset_version_id: str) -> DatasetVersion | None:
        return self.db.get(DatasetVersion, dataset_version_id)

    def list_by_project(self, project_id: str) -> list[DatasetVersion]:
        stmt = (
            select(DatasetVersion)
            .where(DatasetVersion.project_id == project_id)
            .order_by(DatasetVersion.created_at.desc())
        )
        return list(self.db.scalars(stmt))

    def latest_by_role(self, project_id: str, role: str) -> DatasetVersion | None:
        stmt = (
            select(DatasetVersion)
            .where(DatasetVersion.project_id == project_id, DatasetVersion.dataset_role == role)
            .order_by(DatasetVersion.created_at.desc())
            .limit(1)
        )
        return self.db.scalars(stmt).first()
