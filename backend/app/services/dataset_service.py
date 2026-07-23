from io import BytesIO
from pathlib import Path

import pandas as pd
from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.exceptions import AppError, NotFoundError
from app.core.security import sanitize_filename
from app.domain.enums import DatasetRole
from app.repositories.dataset_repository import DatasetRepository
from app.repositories.project_repository import ProjectRepository
from app.services.profiling_service import ProfilingService
from app.storage.object_storage import get_storage
from app.utils.file_utils import get_extension, is_allowed_dataset
from app.utils.hash_utils import sha256_bytes


class DatasetService:
    def __init__(self, db: Session):
        self.db = db
        self.settings = get_settings()
        self.dataset_repo = DatasetRepository(db)
        self.project_repo = ProjectRepository(db)
        self.profiling = ProfilingService()
        self.storage = get_storage()

    async def upload_dataset(self, project_id: str, file: UploadFile, role: DatasetRole):
        project = self.project_repo.get(project_id)
        if project is None:
            raise NotFoundError("PROJECT_NOT_FOUND", "Projeto nao encontrado.")

        if not file.filename or not is_allowed_dataset(file.filename):
            raise AppError(
                "UNSUPPORTED_FILE_TYPE",
                "Tipo de arquivo nao suportado.",
                details="Use CSV ou Parquet.",
            )

        file.file.seek(0)
        content = file.file.read()
        if isinstance(content, str):
            content = content.encode("utf-8")
        if len(content) == 0:
            raise AppError("INVALID_DATASET", "O dataset enviado esta vazio.")
        if len(content) > self.settings.max_upload_size_bytes:
            raise AppError(
                "INVALID_DATASET",
                "O dataset excede o tamanho maximo permitido.",
                details=f"Limite: {self.settings.max_upload_size_mb} MB.",
            )

        filename = sanitize_filename(file.filename)
        file_hash = sha256_bytes(content)
        extension = get_extension(filename)
        dataset_id = self._new_dataset_id()
        base_key = f"projects/{project_id}/datasets/{dataset_id}"
        raw_key = f"{base_key}/raw/{filename}"
        self.storage.save_bytes(raw_key, content, content_type=file.content_type or "application/octet-stream")

        df = self._read_dataframe(content, extension)
        if df.empty or len(df.columns) == 0:
            raise AppError("INVALID_DATASET", "O dataset enviado nao possui linhas ou colunas validas.")

        schema = self.profiling.infer_schema(df)
        profile = self.profiling.profile(df)
        parquet_key = self._try_save_parquet(df, f"{base_key}/processed/{Path(filename).stem}.parquet")

        dataset = self.dataset_repo.create_dataset_version(
            id=dataset_id,
            project_id=project_id,
            dataset_role=role.value,
            filename=filename,
            storage_path=raw_key,
            parquet_path=parquet_key,
            row_count=int(len(df)),
            column_count=int(len(df.columns)),
            schema_json=schema,
            profile_json=profile,
            file_hash=file_hash,
        )
        self.dataset_repo.create_uploaded_file(
            project_id=project_id,
            original_filename=filename,
            storage_path=raw_key,
            file_hash=file_hash,
            content_type=file.content_type or "application/octet-stream",
            size_bytes=len(content),
        )
        return dataset

    def list_project_datasets(self, project_id: str):
        if self.project_repo.get(project_id) is None:
            raise NotFoundError("PROJECT_NOT_FOUND", "Projeto nao encontrado.")
        return self.dataset_repo.list_by_project(project_id)

    def get_dataset(self, dataset_version_id: str):
        dataset = self.dataset_repo.get(dataset_version_id)
        if dataset is None:
            raise NotFoundError("DATASET_NOT_FOUND", "Dataset nao encontrado.")
        return dataset

    def get_profile(self, dataset_version_id: str) -> dict:
        dataset = self.get_dataset(dataset_version_id)
        return {
            "dataset_version_id": dataset.id,
            "profile": dataset.profile_json,
            "schema_": dataset.schema_json,
        }

    def load_dataframe(self, dataset_version_id: str) -> pd.DataFrame:
        dataset = self.get_dataset(dataset_version_id)
        key = dataset.parquet_path or dataset.storage_path
        content = self.storage.read_bytes(key)
        extension = Path(key).suffix.lower()
        return self._read_dataframe(content, extension)

    def _read_dataframe(self, content: bytes, extension: str) -> pd.DataFrame:
        try:
            if extension == ".parquet":
                return pd.read_parquet(BytesIO(content))
            return pd.read_csv(BytesIO(content))
        except Exception as exc:
            raise AppError(
                "INVALID_DATASET",
                "O dataset enviado nao pode ser processado.",
                details=str(exc),
            ) from exc

    def _try_save_parquet(self, df: pd.DataFrame, key: str) -> str | None:
        buffer = BytesIO()
        try:
            df.to_parquet(buffer, index=False)
        except Exception:
            return None
        self.storage.save_bytes(key, buffer.getvalue(), content_type="application/octet-stream")
        return key

    def _new_dataset_id(self) -> str:
        from uuid import uuid4

        return str(uuid4())
