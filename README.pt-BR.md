# DriftPainel

[English version](README.md) | [Portfolio brief](docs/PORTFOLIO.md) | [Resumo para portfolio](docs/PORTFOLIO.pt-BR.md)

DriftPainel é uma plataforma fullstack de MLOps para monitoramento de data drift entre datasets de treino e dados atuais de produção. O sistema cria perfis estatísticos, calcula severidade de drift por feature, prioriza as mudanças mais relevantes e recomenda se o modelo deve continuar em operação, ser monitorado ou passar por retreinamento.

## Objetivo Profissional

O projeto demonstra competências em MLOps, engenharia de machine learning, análise de data drift, testes estatísticos, processamento assíncrono, design de API, dashboards frontend, infraestrutura com Docker e documentação técnica.

## Funcionalidades

- Projetos de monitoramento para modelos e datasets.
- Upload de dataset de treino e dataset atual.
- Inferência de schema e profiling estatístico.
- Detecção de drift numérico, categórico, booleano e temporal.
- Score por feature, score geral e ranking de severidade.
- Alertas para `no_action`, `monitor` e `retrain`.
- Relatórios HTML, Markdown e JSON.
- Histórico de execuções.
- Dashboard React com gráficos e downloads.
- Processamento assíncrono com Celery e Redis.

## Stack

Backend: Python 3.11, FastAPI, SQLAlchemy, Alembic, Pandas, NumPy, SciPy, scikit-learn, Evidently, PyArrow, Celery, Redis, MinIO SDK, Jinja2, pytest e ruff.

Frontend: React, Vite, TypeScript, React Router, TanStack Query, Zustand, Tailwind CSS, Recharts, Vitest e React Testing Library.

Infraestrutura: Docker Compose, PostgreSQL, Redis, MinIO, Makefile e volumes persistentes.

## Arquitetura

O DriftPainel usa um monólito modular com worker assíncrono. A API FastAPI recebe uploads e orquestra regras de aplicação; os serviços acionam repositories e adapters de storage; o worker Celery executa o motor de drift; PostgreSQL guarda metadados e resultados; MinIO ou storage local guarda arquivos e relatórios.

```text
Dashboard React
  -> API REST FastAPI
  -> Serviços de aplicação
  -> Motor de drift
  -> PostgreSQL + MinIO
  -> Worker Celery + Redis
```

## Como Rodar Com Docker

```bash
cp .env.example .env
docker compose up --build
```

Serviços:

- Frontend: `http://localhost:5173`
- Backend OpenAPI: `http://localhost:8000/docs`
- MinIO Console: `http://localhost:9001`

## Como Rodar Localmente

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

## Testes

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

## Documentação Técnica

A pasta `docs/` descreve arquitetura, backend, frontend, drift engine, testes estatísticos, scoring, alertas, modelo de dados, contratos de API, processamento assíncrono, estratégia de testes, deploy, decisões técnicas e roadmap.

## Roadmap

Evoluções planejadas incluem autenticação, multiusuário, features críticas configuráveis, MLflow, Prometheus/Grafana, notificações, agendamento automático, comparação temporal, target drift, concept drift, deploy em nuvem e Kubernetes.
