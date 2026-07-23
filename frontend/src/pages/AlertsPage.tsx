import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { useParams } from 'react-router-dom';
import { acknowledgeAlert, listAlerts } from '../services/alertService';
import { AlertsTable } from '../components/alerts/AlertsTable';
import { EmptyState } from '../components/shared/EmptyState';

export function AlertsPage() {
  const { projectId = '' } = useParams();
  const queryClient = useQueryClient();
  const alerts = useQuery({ queryKey: ['alerts', projectId], queryFn: () => listAlerts(projectId) });
  const acknowledge = useMutation({
    mutationFn: acknowledgeAlert,
    onSuccess: () => void queryClient.invalidateQueries({ queryKey: ['alerts', projectId] })
  });
  return (
    <div className="page-stack">
      {!alerts.data?.length ? <EmptyState label="Nenhum alerta registrado" /> : null}
      <AlertsTable alerts={alerts.data ?? []} onAcknowledge={(alertId) => acknowledge.mutate(alertId)} />
    </div>
  );
}
