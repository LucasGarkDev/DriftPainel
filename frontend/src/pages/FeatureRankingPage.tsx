import { useQuery } from '@tanstack/react-query';
import { useNavigate, useParams } from 'react-router-dom';
import { getFeatureRanking } from '../services/driftService';
import { FeatureRankingTable } from '../components/drift/FeatureRankingTable';
import { LoadingState } from '../components/shared/LoadingState';

export function FeatureRankingPage() {
  const { projectId = '', runId = '' } = useParams();
  const navigate = useNavigate();
  const ranking = useQuery({ queryKey: ['ranking', runId], queryFn: () => getFeatureRanking(runId) });
  if (ranking.isLoading) return <LoadingState />;
  return (
    <FeatureRankingTable
      features={ranking.data ?? []}
      onSelect={(feature) => navigate(`/projects/${projectId}/runs/${runId}/features/${feature.feature_name}`)}
    />
  );
}
