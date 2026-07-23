# Deploy Local

Docker Compose sobe:

- Frontend: porta 5173.
- API: porta 8000.
- PostgreSQL: porta 5433 no host, 5432 dentro da rede Docker.
- Redis: porta 6379.
- MinIO API: porta 9000.
- MinIO Console: porta 9001.

Comandos:

```bash
cp .env.example .env
docker compose up --build
```

Se voce precisar expor o PostgreSQL em outra porta no host, altere `POSTGRES_HOST_PORT` no `.env`. A API e o worker continuam usando `driftpainel-postgres:5432` dentro da rede Docker.

Volumes persistem PostgreSQL, MinIO e storage local. Use `make docker-down` para parar a stack.
