import type { FeatureDriftResult } from '../../types/drift';
import { DriftSeverityBadge } from './DriftSeverityBadge';

interface FeatureRankingTableProps {
  features: FeatureDriftResult[];
  onSelect?: (feature: FeatureDriftResult) => void;
}

export function FeatureRankingTable({ features, onSelect }: FeatureRankingTableProps) {
  const sorted = [...features].sort((a, b) => b.severity_score - a.severity_score);
  return (
    <div className="table-wrap">
      <table>
        <thead>
          <tr>
            <th>Feature</th>
            <th>Tipo</th>
            <th>Score</th>
            <th>Severidade</th>
            <th>Teste</th>
            <th>p-value</th>
          </tr>
        </thead>
        <tbody>
          {sorted.map((feature) => (
            <tr key={feature.id} onClick={() => onSelect?.(feature)}>
              <td>{feature.feature_name}</td>
              <td>{feature.feature_type}</td>
              <td>{feature.severity_score.toFixed(2)}</td>
              <td>
                <DriftSeverityBadge label={feature.severity_label} />
              </td>
              <td>{feature.statistical_test}</td>
              <td>{feature.p_value == null ? '-' : feature.p_value.toExponential(2)}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
