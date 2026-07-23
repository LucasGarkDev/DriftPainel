# Decisoes do Projeto

React foi escolhido por componentizacao, ecossistema de dashboards e compatibilidade com Vite/TypeScript.

FastAPI foi escolhido por contratos OpenAPI, tipagem e boa integracao com bibliotecas Python de ML.

Celery + Redis isola analises pesadas da request HTTP, evitando timeouts.

PostgreSQL guarda metadados relacionais, historico, status e resultados.

MinIO guarda arquivos grandes fora do banco, mantendo compatibilidade S3.

Evidently + Custom Engine combina biblioteca consolidada com logica estatistica explicavel e testavel.

Microservicos puros ficaram fora da v1 para reduzir complexidade operacional sem perder modularidade interna.
