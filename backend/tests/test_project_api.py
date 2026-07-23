from app.core.database import SessionLocal
from app.schemas.project_schema import ProjectCreate
from app.services.project_service import ProjectService


def test_create_and_list_projects():
    db = SessionLocal()
    try:
        service = ProjectService(db)
        created = service.create_project(ProjectCreate(name="Fraude", description="cartoes"))
        projects = service.list_projects()
    finally:
        db.close()
    assert created.name == "Fraude"
    assert projects[0].name == "Fraude"
