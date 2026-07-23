import { useQuery } from '@tanstack/react-query';
import { Link, useParams } from 'react-router-dom';
import { listAlerts } from '../services/alertService';
import { listDatasets } from '../services/datasetService';
import { listDriftRuns } from '../services/driftService';
import { getProject } from '../services/projectService';
import { MetricCard } from '../components/shared/MetricCard';
import { StatusBadge } from '../components/shared/StatusBadge';
import { LoadingState } from '../components/shared/LoadingState';

export function ProjectDetailPage() {
  const { projectId = '' } = useParams();
  const project = useQuery({ queryKey: ['project', projectId], queryFn: () => getProject(projectId) });
  const datasets = useQuery({ queryKey: ['datasets', projectId], queryFn: () => listDatasets(projectId) });
  const runs = useQuery({ queryKey: ['drift-runs', projectId], queryFn: () => listDriftRuns(projectId) });
  const alerts = useQuery({ queryKey: ['alerts', projectId], queryFn: () => listAlerts(projectId) });
  const latestRun = runs.data?.[0];

  if (project.isLoading) return <LoadingState />;

  return (
    <div className="page-stack">
      <section className="section-head">
        <div>
          <h2>{project.data?.name}</h2>
          <p>{project.data?.description}</p>
        </div>
        <div className="button-row">
          <Link to={`/projects/${projectId}/upload`}>Upload</Link>
          <Link to={`/projects/${projectId}/alerts`}>Alertas</Link>
          <Link to={`/projects/${projectId}/reports`}>Relatorios</Link>
        </div>
      </section>
      <div className="metric-grid">
        <MetricCard title="Datasets" value={datasets.data?.length ?? 0} />
        <MetricCard title="Drift runs" value={runs.data?.length ?? 0} />
        <MetricCard title="Score" value={latestRun?.overall_drift_score?.toFixed(1) ?? '-'} />
        <MetricCard title="Alertas" value={alerts.data?.length ?? 0} />
      </div>
      <div className="table-wrap">
        <table>
          <thead>
            <tr><th>Run</th><th>Status</th><th>Score</th><th>Decisao</th><th /></tr>
          </thead>
          <tbody>
            {runs.data?.map((run) => (
              <tr key={run.id}>
                <td>{run.id.slice(0, 8)}</td>
                <td><StatusBadge value={run.status} /></td>
                <td>{run.overall_drift_score ?? '-'}</td>
                <td>{run.decision ?? '-'}</td>
                <td><Link to={`/projects/${projectId}/runs/${run.id}`}>Abrir</Link></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
