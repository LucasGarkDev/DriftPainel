from fastapi import APIRouter, Depends, File, UploadFile, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.domain.enums import DatasetRole
from app.schemas.dataset_schema import DatasetProfileRead, DatasetVersionRead
from app.services.dataset_service import DatasetService

router = APIRouter(prefix="/api", tags=["datasets"])


@router.post(
    "/projects/{project_id}/datasets/upload-training",
    response_model=DatasetVersionRead,
    status_code=status.HTTP_201_CREATED,
)
async def upload_training_dataset(project_id: str, file: UploadFile = File(...), db: Session = Depends(get_db)):
    return await DatasetService(db).upload_dataset(project_id, file, DatasetRole.TRAINING)


@router.post(
    "/projects/{project_id}/datasets/upload-current",
    response_model=DatasetVersionRead,
    status_code=status.HTTP_201_CREATED,
)
async def upload_current_dataset(project_id: str, file: UploadFile = File(...), db: Session = Depends(get_db)):
    return await DatasetService(db).upload_dataset(project_id, file, DatasetRole.CURRENT)


@router.get("/projects/{project_id}/datasets", response_model=list[DatasetVersionRead])
def list_project_datasets(project_id: str, db: Session = Depends(get_db)):
    return DatasetService(db).list_project_datasets(project_id)


@router.get("/datasets/{dataset_version_id}", response_model=DatasetVersionRead)
def get_dataset(dataset_version_id: str, db: Session = Depends(get_db)):
    return DatasetService(db).get_dataset(dataset_version_id)


@router.get("/datasets/{dataset_version_id}/profile", response_model=DatasetProfileRead)
def get_dataset_profile(dataset_version_id: str, db: Session = Depends(get_db)):
    return DatasetService(db).get_profile(dataset_version_id)
