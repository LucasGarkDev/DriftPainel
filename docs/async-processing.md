# Processamento Assincrono

Ao criar uma drift run:

1. A API cria `drift_runs` com status `pending`.
2. Cria `analysis_jobs`.
3. Dispara `run_drift_analysis.delay(...)`.
4. Retorna `drift_run_id` e `job_id`.

Worker:

1. Marca run/job como `running`.
2. Carrega datasets do storage.
3. Executa `DriftAnalysisPipeline`.
4. Persiste `feature_drift_results`.
5. Atualiza score e decisao.
6. Cria alerta.
7. Gera HTML, Markdown e JSON.
8. Marca run/job como `success`.

Em erro, run/job viram `failed` com `error_message`. Em ambiente sem Celery instalado, ha fallback local para manter testes executaveis.
