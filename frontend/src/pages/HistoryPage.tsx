import { useQuery } from '@tanstack/react-query';
import { Link } from 'react-router-dom';
import { listDriftRuns } from '../services/driftService';
import { listProjects } from '../services/projectService';
import { StatusBadge } from '../components/shared/StatusBadge';

export function HistoryPage() {
  const projects = useQuery({ queryKey: ['projects'], queryFn: listProjects });
  const projectId = projects.data?.[0]?.id;
  const runs = useQuery({
    queryKey: ['drift-runs', projectId],
    queryFn: () => listDriftRuns(projectId!),
    enabled: Boolean(projectId)
  });
  return (
    <div className="table-wrap">
      <table>
        <thead>
          <tr><th>Projeto</th><th>Run</th><th>Status</th><th>Score</th><th>Decisao</th><th>Data</th></tr>
        </thead>
        <tbody>
          {runs.data?.map((run) => (
            <tr key={run.id}>
              <td>{projectId?.slice(0, 8)}</td>
              <td><Link to={`/projects/${run.project_id}/runs/${run.id}`}>{run.id.slice(0, 8)}</Link></td>
              <td><StatusBadge value={run.status} /></td>
              <td>{run.overall_drift_score ?? '-'}</td>
              <td>{run.decision ?? '-'}</td>
              <td>{new Date(run.created_at).toLocaleString()}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
