import { useMemo } from 'react';
import { useQuery } from '@tanstack/react-query';
import { useParams } from 'react-router-dom';
import { getFeatureRanking } from '../services/driftService';
import { AlertDecisionCard } from '../components/drift/AlertDecisionCard';
import { DriftSeverityBadge } from '../components/drift/DriftSeverityBadge';
import { FeatureDistributionChart } from '../components/drift/FeatureDistributionChart';
import { MetricCard } from '../components/shared/MetricCard';
import { LoadingState } from '../components/shared/LoadingState';

export function FeatureDetailPage() {
  const { runId = '', featureName = '' } = useParams();
  const ranking = useQuery({ queryKey: ['ranking', runId], queryFn: () => getFeatureRanking(runId) });
  const feature = useMemo(
    () => ranking.data?.find((item) => item.feature_name === decodeURIComponent(featureName)),
    [featureName, ranking.data]
  );
  if (ranking.isLoading) return <LoadingState />;
  if (!feature) return <MetricCard title="Feature" value="Nao encontrada" />;

  return (
    <div className="page-stack">
      <section className="section-head">
        <div>
          <h2>{feature.feature_name}</h2>
          <p>{feature.statistical_test}</p>
        </div>
        <DriftSeverityBadge label={feature.severity_label} />
      </section>
      <div className="metric-grid">
        <MetricCard title="Score" value={feature.severity_score.toFixed(2)} />
        <MetricCard title="p-value" value={feature.p_value?.toExponential(2) ?? '-'} />
        <MetricCard title="Distancia" value={feature.distance_metric?.toFixed(4) ?? '-'} />
        <MetricCard title="Nulos atual" value={`${(feature.current_missing_rate * 100).toFixed(1)}%`} />
      </div>
      <FeatureDistributionChart feature={feature} />
      <pre className="json-panel">{JSON.stringify(feature.details_json, null, 2)}</pre>
      <AlertDecisionCard decision={feature.severity_score >= 70 ? 'retrain' : feature.severity_score >= 40 ? 'monitor' : 'no_action'} />
    </div>
  );
}
