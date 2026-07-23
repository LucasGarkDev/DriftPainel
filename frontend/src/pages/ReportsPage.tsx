import { useQuery } from '@tanstack/react-query';
import { useParams } from 'react-router-dom';
import { listDriftRuns } from '../services/driftService';
import { ReportDownloadCard } from '../components/reports/ReportDownloadCard';
import { EmptyState } from '../components/shared/EmptyState';

export function ReportsPage() {
  const { projectId = '' } = useParams();
  const runs = useQuery({ queryKey: ['drift-runs', projectId], queryFn: () => listDriftRuns(projectId) });
  const successfulRuns = runs.data?.filter((run) => run.status === 'success') ?? [];
  return (
    <div className="page-stack">
      {!successfulRuns.length ? <EmptyState label="Nenhum relatorio disponivel" /> : null}
      {successfulRuns.map((run) => (
        <ReportDownloadCard key={run.id} runId={run.id} />
      ))}
    </div>
  );
}
