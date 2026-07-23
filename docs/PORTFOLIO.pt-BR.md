# Resumo de Portfólio: DriftPainel

## Pitch Curto

Plataforma fullstack de MLOps que detecta data drift entre datasets de treino e dados atuais, ranqueia severidade por feature e gera recomendações práticas de retreinamento.

## Problema

Modelos de machine learning podem perder qualidade quando os dados de produção mudam. Times precisam comparar datasets de referência e dados atuais, entender quais features mudaram e decidir quando monitorar ou retreinar.

## Solução

O DriftPainel combina backend FastAPI, worker assíncrono Celery, motor estatístico de drift, armazenamento de metadados em PostgreSQL, storage de arquivos em MinIO e dashboard React. O usuário envia datasets, executa análises, avalia scores de severidade e baixa relatórios gerados.

## Destaques Técnicos

- Backend em monólito modular com serviços, repositories e adapters de storage.
- Detecção de drift em features numéricas, categóricas, booleanas e temporais.
- Scoring de severidade com indicadores globais e por feature.
- Processamento assíncrono com Celery e Redis.
- Geração de relatórios em Markdown, HTML e JSON.
- Dashboard React com gráficos, histórico e downloads.
- Ambiente Docker Compose com PostgreSQL, Redis e MinIO.

## Stack

Python, FastAPI, SQLAlchemy, Alembic, Pandas, NumPy, SciPy, scikit-learn, Evidently, Celery, Redis, PostgreSQL, MinIO, React, TypeScript, Vite, TanStack Query, Zustand, Tailwind CSS, Recharts, Docker.

## Valor Para Portfólio

Este projeto é indicado para uma seção de portfólio sobre MLOps, engenharia de dados, arquitetura backend, análise estatística e entrega fullstack com foco em produção.
