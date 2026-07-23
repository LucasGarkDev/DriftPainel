import { useMemo } from 'react';
import { useQuery } from '@tanstack/react-query';
import { Link, useParams } from 'react-router-dom';
import { getFeatureRanking, getDriftRun } from '../services/driftService';
import { AlertDecisionCard } from '../components/drift/AlertDecisionCard';
import { DriftScoreGauge } from '../components/drift/DriftScoreGauge';
import { FeatureDistributionChart } from '../components/drift/FeatureDistributionChart';
import { FeatureRankingTable } from '../components/drift/FeatureRankingTable';
import { RunStatusTimeline } from '../components/drift/RunStatusTimeline';
import { ReportDownloadCard } from '../components/reports/ReportDownloadCard';
import { LoadingState } from '../components/shared/LoadingState';

export function DriftRunDetailsPage() {
  const { projectId = '', runId = '' } = useParams();
  const run = useQuery({ queryKey: ['drift-run', runId], queryFn: () => getDriftRun(runId), refetchInterval: 5000 });
  const ranking = useQuery({
    queryKey: ['ranking', runId],
    queryFn: () => getFeatureRanking(runId),
    enabled: run.data?.status === 'success'
  });
  const topFeature = useMemo(() => ranking.data?.[0], [ranking.data]);

  if (run.isLoading) return <LoadingState />;

  return (
    <div className="page-stack">
      {run.data ? <RunStatusTimeline status={run.data.status} /> : null}
      <div className="dashboard-grid">
        <DriftScoreGauge score={run.data?.overall_drift_score} />
        <AlertDecisionCard decision={run.data?.decision} />
      </div>
      <div className="button-row">
        <Link to={`/projects/${projectId}/runs/${runId}/features`}>Ranking completo</Link>
        <Link to={`/projects/${projectId}/reports`}>Relatorios</Link>
      </div>
      <FeatureRankingTable
        features={ranking.data?.slice(0, 8) ?? []}
        onSelect={(feature) => {
          window.location.href = `/projects/${projectId}/runs/${runId}/features/${feature.feature_name}`;
        }}
      />
      <FeatureDistributionChart feature={topFeature} />
      <ReportDownloadCard runId={run.data?.status === 'success' ? runId : undefined} />
    </div>
  );
}
