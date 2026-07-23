import { useQuery } from '@tanstack/react-query';
import { listAlerts } from '../services/alertService';
import { listDriftRuns } from '../services/driftService';
import { listProjects } from '../services/projectService';
import { AlertDecisionCard } from '../components/drift/AlertDecisionCard';
import { DriftScoreGauge } from '../components/drift/DriftScoreGauge';
import { MetricCard } from '../components/shared/MetricCard';
import { LoadingState } from '../components/shared/LoadingState';

export function DashboardPage() {
  const projects = useQuery({ queryKey: ['projects'], queryFn: listProjects });
  const firstProject = projects.data?.[0];
  const runs = useQuery({
    queryKey: ['drift-runs', firstProject?.id],
    queryFn: () => listDriftRuns(firstProject!.id),
    enabled: Boolean(firstProject)
  });
  const alerts = useQuery({
    queryKey: ['alerts', firstProject?.id],
    queryFn: () => listAlerts(firstProject!.id),
    enabled: Boolean(firstProject)
  });
  const latestRun = runs.data?.[0];
  const openAlerts = alerts.data?.filter((alert) => !alert.acknowledged_at).length ?? 0;

  if (projects.isLoading) return <LoadingState />;

  return (
    <div className="page-stack">
      <div className="metric-grid">
        <MetricCard title="Projetos" value={projects.data?.length ?? 0} subtitle="monitoramentos cadastrados" />
        <MetricCard title="Ultima analise" value={latestRun?.status ?? 'sem run'} subtitle={firstProject?.name ?? 'crie um projeto'} />
        <MetricCard title="Score atual" value={latestRun?.overall_drift_score?.toFixed(1) ?? '-'} status={latestRun?.decision === 'retrain' ? 'critical' : latestRun?.decision === 'monitor' ? 'warning' : 'good'} />
        <MetricCard title="Alertas abertos" value={openAlerts} status={openAlerts > 0 ? 'warning' : 'good'} />
      </div>
      <div className="dashboard-grid">
        <DriftScoreGauge score={latestRun?.overall_drift_score} />
        <AlertDecisionCard decision={latestRun?.decision} />
      </div>
    </div>
  );
}
