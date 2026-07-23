from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundError
from app.repositories.project_repository import ProjectRepository
from app.schemas.project_schema import ProjectCreate, ProjectUpdate


class ProjectService:
    def __init__(self, db: Session):
        self.repo = ProjectRepository(db)

    def create_project(self, payload: ProjectCreate):
        return self.repo.create(name=payload.name, description=payload.description)

    def list_projects(self):
        return self.repo.list()

    def get_project(self, project_id: str):
        project = self.repo.get(project_id)
        if project is None:
            raise NotFoundError("PROJECT_NOT_FOUND", "Projeto nao encontrado.")
        return project

    def update_project(self, project_id: str, payload: ProjectUpdate):
        project = self.get_project(project_id)
        return self.repo.update(project, name=payload.name, description=payload.description)

    def delete_project(self, project_id: str) -> None:
        project = self.get_project(project_id)
        self.repo.delete(project)
