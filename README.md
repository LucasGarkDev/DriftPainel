# DriftPainel

[Portuguese version](README.pt-BR.md) | [Portfolio brief](docs/PORTFOLIO.md) | [Resumo para portfolio](docs/PORTFOLIO.pt-BR.md)

DriftPainel is a full-stack MLOps platform for monitoring data drift between training datasets and current production data. It profiles uploaded datasets, calculates drift severity per feature, ranks the most relevant changes, and recommends whether the model should keep running, be monitored, or be retrained.

## Professional Goal

This project demonstrates applied MLOps, machine learning engineering, data drift analysis, statistical testing, asynchronous processing, API design, frontend dashboards, Docker-based infrastructure, and technical documentation.

## Features

- Monitoring projects for model and dataset tracking.
- Upload of reference training data and current data.
- Schema inference and statistical profiling.
- Numeric, categorical, boolean, and temporal drift detection.
- Feature-level drift score, global score, and severity ranking.
- Alert states for `no_action`, `monitor`, and `retrain`.
- HTML, Markdown, and JSON reports.
- Execution history.
- React dashboard with charts and downloadable reports.
- Asynchronous processing with Celery and Redis.

## Tech Stack

Backend: Python 3.11, FastAPI, SQLAlchemy, Alembic, Pandas, NumPy, SciPy, scikit-learn, Evidently, PyArrow, Celery, Redis, MinIO SDK, Jinja2, pytest, and ruff.

Frontend: React, Vite, TypeScript, React Router, TanStack Query, Zustand, Tailwind CSS, Recharts, Vitest, and React Testing Library.

Infrastructure: Docker Compose, PostgreSQL, Redis, MinIO, Makefile, and persistent volumes.

## Architecture

DriftPainel follows a modular monolith with an asynchronous worker. The FastAPI backend receives uploads and orchestrates application rules; services call repositories and storage adapters; the Celery worker executes the drift engine; PostgreSQL stores metadata and results; MinIO or local storage keeps uploaded files and generated reports.

```text
React Dashboard
  -> FastAPI REST API
  -> Application Services
  -> Drift Engine
  -> PostgreSQL + MinIO
  -> Celery Worker + Redis
```

## Run With Docker

```bash
cp .env.example .env
docker compose up --build
```

Services:

- Frontend: `http://localhost:5173`
- Backend OpenAPI: `http://localhost:8000/docs`
- MinIO Console: `http://localhost:9001`

## Run Locally

Backend:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Worker:

```bash
cd backend
celery -A app.workers.celery_app.celery_app worker --loglevel=info
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

## Tests

Backend:

```bash
cd backend
pytest
```

Frontend:

```bash
cd frontend
npm run test
```

## Technical Documentation

The `docs/` directory covers architecture, backend, frontend, drift engine, statistical tests, scoring, alert rules, data model, API contracts, asynchronous processing, testing strategy, deployment, technical decisions, and roadmap.

## Roadmap

Planned improvements include authentication, multi-user support, configurable critical features, MLflow integration, Prometheus/Grafana observability, notifications, scheduled monitoring, temporal comparisons, target drift, concept drift, cloud deployment, and Kubernetes.
