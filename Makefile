.PHONY: install-backend install-frontend run-backend run-worker run-frontend test-backend test-frontend docker-up docker-down migrate lint-backend

install-backend:
	cd backend && pip install -r requirements.txt

install-frontend:
	cd frontend && npm install

run-backend:
	cd backend && uvicorn app.main:app --reload

run-worker:
	cd backend && celery -A app.workers.celery_app.celery_app worker --loglevel=info

run-frontend:
	cd frontend && npm run dev

test-backend:
	cd backend && pytest

test-frontend:
	cd frontend && npm run test

docker-up:
	docker compose up --build

docker-down:
	docker compose down

migrate:
	cd backend && alembic upgrade head

lint-backend:
	cd backend && ruff check .
