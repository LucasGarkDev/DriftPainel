# DriftPainel Portfolio Brief

## Short Pitch

Full-stack MLOps platform that detects data drift between training and current datasets, ranks feature-level severity, and produces actionable retraining recommendations.

## Problem

Machine learning models can degrade when production data changes. Teams need a practical way to compare reference and current datasets, understand which features changed, and decide when monitoring or retraining is required.

## Solution

DriftPainel combines a FastAPI backend, an asynchronous Celery worker, a statistical drift engine, PostgreSQL metadata storage, MinIO file storage, and a React dashboard. Users upload datasets, run drift analysis, inspect severity scores, and download generated reports.

## Technical Highlights

- Modular monolith backend with isolated services, repositories, and storage adapters.
- Drift detection for numeric, categorical, boolean, and temporal features.
- Severity scoring that produces both global and feature-level indicators.
- Asynchronous job processing with Celery and Redis.
- Report generation in Markdown, HTML, and JSON.
- React dashboard with charts, history, and downloadable artifacts.
- Docker Compose environment with PostgreSQL, Redis, and MinIO.

## Stack

Python, FastAPI, SQLAlchemy, Alembic, Pandas, NumPy, SciPy, scikit-learn, Evidently, Celery, Redis, PostgreSQL, MinIO, React, TypeScript, Vite, TanStack Query, Zustand, Tailwind CSS, Recharts, Docker.

## Portfolio Value

This project is suited for a portfolio section focused on MLOps, data engineering, backend architecture, statistical analysis, and production-oriented full-stack delivery.
