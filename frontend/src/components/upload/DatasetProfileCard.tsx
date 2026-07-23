import type { DatasetVersion } from '../../types/dataset';
import { StatusBadge } from '../shared/StatusBadge';

export function DatasetProfileCard({ dataset }: { dataset: DatasetVersion }) {
  const numericCount = dataset.schema_json.columns.filter((column) => column.inferred_type === 'numeric').length;
  const categoricalCount = dataset.schema_json.columns.filter((column) => column.inferred_type === 'categorical').length;
  return (
    <section className="profile-card">
      <div className="profile-head">
        <div>
          <strong>{dataset.filename}</strong>
          <span>{dataset.file_hash.slice(0, 12)}</span>
        </div>
        <StatusBadge value={dataset.dataset_role} />
      </div>
      <div className="profile-grid">
        <span>{dataset.row_count} linhas</span>
        <span>{dataset.column_count} colunas</span>
        <span>{numericCount} numericas</span>
        <span>{categoricalCount} categoricas</span>
      </div>
    </section>
  );
}
