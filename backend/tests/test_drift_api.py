from app.core.database import SessionLocal
from app.services.drift_analysis_service import DriftAnalysisService


def test_drift_api_creates_run_and_ranking(project, uploaded_pair):
    training, current = uploaded_pair
    db = SessionLocal()
    try:
        service = DriftAnalysisService(db)
        run, _ = service.create_drift_run(project["id"], training["id"], current["id"])
        ranking = service.get_ranking(run.id)
        decision = service.get_decision(run.id)
    finally:
        db.close()
    assert len(ranking) >= 1
    assert decision["decision"] in {"no_action", "monitor", "retrain"}
