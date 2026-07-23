# Backend

O backend usa FastAPI, SQLAlchemy, Alembic, Celery, Pandas/SciPy e adapters de storage.

Camadas:

- API: rotas finas em `app/api/routes`.
- Schemas: contratos Pydantic em `app/schemas`.
- Services: regras de aplicacao em `app/services`.
- Domain: enums e dataclasses de resultado.
- Drift: engines, detectores, scoring e pipeline.
- Repositories: acesso SQLAlchemy.
- Storage: adapters local e MinIO.
- Workers: Celery e fallback local para testes.
- Reports: geradores HTML, Markdown e JSON.

As rotas nao executam estatistica nem manipulam SQL diretamente. O startup cria tabelas em desenvolvimento; Alembic cobre o caminho formal de migration.
