from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.domain.enums import ReportType
from app.services.report_service import ReportService

router = APIRouter(prefix="/api/drift-runs", tags=["reports"])


@router.get("/{drift_run_id}/report/html")
def get_html_report(drift_run_id: str, db: Session = Depends(get_db)):
    content = ReportService(db).get_report_content(drift_run_id, ReportType.HTML)
    return Response(
        content=content,
        media_type="text/html",
        headers={"Content-Disposition": f'attachment; filename="drift-report-{drift_run_id}.html"'},
    )


@router.get("/{drift_run_id}/report/markdown")
def get_markdown_report(drift_run_id: str, db: Session = Depends(get_db)):
    content = ReportService(db).get_report_content(drift_run_id, ReportType.MARKDOWN)
    return Response(
        content=content,
        media_type="text/markdown",
        headers={"Content-Disposition": f'attachment; filename="drift-report-{drift_run_id}.md"'},
    )


@router.get("/{drift_run_id}/report/json")
def get_json_report(drift_run_id: str, db: Session = Depends(get_db)):
    return ReportService(db).get_report_content(drift_run_id, ReportType.JSON)
