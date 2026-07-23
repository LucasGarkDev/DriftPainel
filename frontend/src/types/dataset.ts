export interface DatasetColumnSchema {
  name: string;
  inferred_type: string;
  pandas_dtype: string;
  missing_rate: number;
  cardinality: number;
  unique_count: number;
  examples: string[];
}

export interface DatasetVersion {
  id: string;
  project_id: string;
  dataset_role: 'training' | 'current';
  filename: string;
  row_count: number;
  column_count: number;
  schema_json: {
    row_count: number;
    column_count: number;
    columns: DatasetColumnSchema[];
  };
  profile_json: DatasetProfile;
  file_hash: string;
  created_at: string;
}

export interface DatasetProfile {
  rows: number;
  columns: number;
  column_profiles: Record<string, Record<string, unknown>>;
}
