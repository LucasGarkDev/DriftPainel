from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import (
    alert_routes,
    dataset_routes,
    drift_routes,
    health_routes,
    job_routes,
    project_routes,
    report_routes,
)
from app.core.config import get_settings
from app.core.database import init_db
from app.core.exceptions import register_exception_handlers
from app.core.logging import configure_logging

settings = get_settings()
configure_logging()

app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="API REST para monitoramento de data drift em projetos de Machine Learning.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

register_exception_handlers(app)

app.include_router(health_routes.router)
app.include_router(project_routes.router)
app.include_router(dataset_routes.router)
app.include_router(drift_routes.router)
app.include_router(report_routes.router)
app.include_router(alert_routes.router)
app.include_router(job_routes.router)


@app.on_event("startup")
def startup() -> None:
    init_db()
