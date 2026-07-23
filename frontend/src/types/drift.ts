export type DriftDecision = 'no_action' | 'monitor' | 'retrain';
export type DriftStatus = 'pending' | 'running' | 'success' | 'failed';

export interface DriftRun {
  id: string;
  project_id: string;
  training_dataset_version_id: string;
  current_dataset_version_id: string;
  status: DriftStatus;
  overall_drift_score?: number | null;
  decision?: DriftDecision | null;
  started_at?: string | null;
  finished_at?: string | null;
  error_message?: string | null;
  created_at: string;
}

export interface DriftRunCreate {
  training_dataset_version_id: string;
  current_dataset_version_id: string;
  engine: 'custom' | 'evidently';
}

export interface DriftRunCreated {
  drift_run_id: string;
  job_id: string;
  status: DriftStatus;
}

export interface FeatureDriftResult {
  id: string;
  drift_run_id: string;
  feature_name: string;
  feature_type: string;
  drift_detected: boolean;
  severity_score: number;
  severity_label: 'none' | 'low' | 'moderate' | 'high' | 'severe';
  statistical_test: string;
  p_value?: number | null;
  distance_metric?: number | null;
  train_missing_rate: number;
  current_missing_rate: number;
  train_summary_json: Record<string, unknown>;
  current_summary_json: Record<string, unknown>;
  details_json: Record<string, unknown>;
  created_at: string;
}

export interface DriftDecisionRead {
  drift_run_id: string;
  overall_drift_score?: number | null;
  decision?: DriftDecision | null;
  status: DriftStatus;
}
