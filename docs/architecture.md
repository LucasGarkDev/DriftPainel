# Arquitetura

DriftPainel foi implementado como Modular Monolith com worker assincrono e dashboard orientado por API. O backend concentra modulos de projetos, datasets, drift, alertas, relatorios, storage e jobs dentro de uma unica aplicacao FastAPI, mantendo limites claros por pacote.

Fluxo principal:

1. React envia requisicoes REST para FastAPI.
2. A API valida contratos Pydantic e chama services.
3. Services persistem metadados em PostgreSQL e arquivos em MinIO/local storage.
4. A criacao de drift run agenda uma task Celery.
5. O worker carrega datasets, executa o drift engine, salva resultados, gera alertas e relatorios.
6. O frontend consulta status, ranking, decisao e downloads.

Containers: `driftpainel-frontend`, `driftpainel-api`, `driftpainel-worker`, `driftpainel-postgres`, `driftpainel-redis` e `driftpainel-minio`.

Trade-off: evita microservicos prematuros, mas preserva separacao por camadas para extracao futura de modulos.
