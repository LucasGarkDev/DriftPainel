export interface DriftAlert {
  id: string;
  drift_run_id: string;
  alert_type: string;
  severity: 'info' | 'warning' | 'critical';
  message: string;
  recommendation: string;
  acknowledged_at?: string | null;
  created_at: string;
}
