export interface AnalysisJob {
  id: string;
  drift_run_id: string;
  celery_task_id?: string | null;
  status: string;
  started_at?: string | null;
  finished_at?: string | null;
  error_message?: string | null;
  created_at: string;
}
