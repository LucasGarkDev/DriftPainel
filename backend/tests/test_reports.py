from app.core.database import SessionLocal
from app.domain.enums import ReportType
from app.services.drift_analysis_service import DriftAnalysisService
from app.services.report_service import ReportService


def test_reports_are_generated(project, uploaded_pair):
    training, current = uploaded_pair
    db = SessionLocal()
    try:
        run, _ = DriftAnalysisService(db).create_drift_run(project["id"], training["id"], current["id"])
        report_service = ReportService(db)
        html = report_service.get_report_content(run.id, ReportType.HTML)
        markdown = report_service.get_report_content(run.id, ReportType.MARKDOWN)
        json_report = report_service.get_report_content(run.id, ReportType.JSON)
    finally:
        db.close()
    assert "DriftPainel Drift Report" in html
    assert "# DriftPainel Drift Report" in markdown
    assert json_report["title"] == "DriftPainel Drift Report"
