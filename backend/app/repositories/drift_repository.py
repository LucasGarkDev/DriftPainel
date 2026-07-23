from datetime import datetime, timezone

from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.models.drift_model import DriftRun, FeatureDriftResult


class DriftRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_run(self, **values) -> DriftRun:
        run = DriftRun(**values)
        self.db.add(run)
        self.db.commit()
        self.db.refresh(run)
        return run

    def get_run(self, drift_run_id: str) -> DriftRun | None:
        return self.db.get(DriftRun, drift_run_id)

    def list_runs_by_project(self, project_id: str) -> list[DriftRun]:
        stmt = select(DriftRun).where(DriftRun.project_id == project_id).order_by(DriftRun.created_at.desc())
        return list(self.db.scalars(stmt))

    def update_run(self, run: DriftRun, **values) -> DriftRun:
        for key, value in values.items():
            setattr(run, key, value)
        self.db.add(run)
        self.db.commit()
        self.db.refresh(run)
        return run

    def mark_started(self, run: DriftRun) -> DriftRun:
        return self.update_run(run, status="running", started_at=datetime.now(timezone.utc), error_message=None)

    def save_feature_results(self, drift_run_id: str, rows: list[dict]) -> list[FeatureDriftResult]:
        self.db.execute(delete(FeatureDriftResult).where(FeatureDriftResult.drift_run_id == drift_run_id))
        results = [FeatureDriftResult(drift_run_id=drift_run_id, **row) for row in rows]
        self.db.add_all(results)
        self.db.commit()
        for result in results:
            self.db.refresh(result)
        return results

    def list_features(self, drift_run_id: str) -> list[FeatureDriftResult]:
        stmt = select(FeatureDriftResult).where(FeatureDriftResult.drift_run_id == drift_run_id)
        return list(self.db.scalars(stmt))

    def ranking(self, drift_run_id: str) -> list[FeatureDriftResult]:
        stmt = (
            select(FeatureDriftResult)
            .where(FeatureDriftResult.drift_run_id == drift_run_id)
            .order_by(FeatureDriftResult.severity_score.desc(), FeatureDriftResult.feature_name.asc())
        )
        return list(self.db.scalars(stmt))
