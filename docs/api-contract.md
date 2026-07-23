# Contrato de API

Health:

- `GET /api/health`

Projects:

- `POST /api/projects`
- `GET /api/projects`
- `GET /api/projects/{project_id}`
- `PATCH /api/projects/{project_id}`
- `DELETE /api/projects/{project_id}`

Datasets:

- `POST /api/projects/{project_id}/datasets/upload-training`
- `POST /api/projects/{project_id}/datasets/upload-current`
- `GET /api/projects/{project_id}/datasets`
- `GET /api/datasets/{dataset_version_id}`
- `GET /api/datasets/{dataset_version_id}/profile`

Drift:

- `POST /api/projects/{project_id}/drift-runs`
- `GET /api/projects/{project_id}/drift-runs`
- `GET /api/drift-runs/{drift_run_id}`
- `GET /api/drift-runs/{drift_run_id}/features`
- `GET /api/drift-runs/{drift_run_id}/ranking`
- `GET /api/drift-runs/{drift_run_id}/decision`

Reports:

- `GET /api/drift-runs/{drift_run_id}/report/html`
- `GET /api/drift-runs/{drift_run_id}/report/markdown`
- `GET /api/drift-runs/{drift_run_id}/report/json`

Alerts e Jobs:

- `GET /api/projects/{project_id}/alerts`
- `POST /api/alerts/{alert_id}/acknowledge`
- `GET /api/jobs/{job_id}/status`

Erros seguem o formato `{ "error": { "code", "message", "details" } }`.
