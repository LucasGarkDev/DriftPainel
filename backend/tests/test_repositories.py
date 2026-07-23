from app.core.database import SessionLocal
from app.repositories.project_repository import ProjectRepository


def test_project_repository_saves_and_reads():
    db = SessionLocal()
    try:
        repo = ProjectRepository(db)
        project = repo.create("Repo test", "desc")
        assert repo.get(project.id).name == "Repo test"
        assert len(repo.list()) == 1
    finally:
        db.close()
