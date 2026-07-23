# Modelo de Dados

PostgreSQL armazena metadados e resultados; MinIO/local storage armazena datasets e relatorios.

Tabelas:

- `projects`: projetos de monitoramento.
- `dataset_versions`: datasets versionados com role `training` ou `current`.
- `uploaded_files`: auditoria de uploads.
- `drift_runs`: execucoes de drift.
- `feature_drift_results`: resultado por feature.
- `drift_alerts`: alertas e recomendacoes.
- `drift_reports`: paths dos relatorios.
- `analysis_jobs`: status de processamento assincrono.

Arquivos originais nunca sao sobrescritos. O hash SHA-256 e salvo para auditoria.
