import type { DriftAlert } from '../../types/alert';
import { StatusBadge } from '../shared/StatusBadge';

interface AlertsTableProps {
  alerts: DriftAlert[];
  onAcknowledge?: (alertId: string) => void;
}

export function AlertsTable({ alerts, onAcknowledge }: AlertsTableProps) {
  return (
    <div className="table-wrap">
      <table>
        <thead>
          <tr>
            <th>Severidade</th>
            <th>Mensagem</th>
            <th>Recomendacao</th>
            <th>Status</th>
            <th />
          </tr>
        </thead>
        <tbody>
          {alerts.map((alert) => (
            <tr key={alert.id}>
              <td>
                <StatusBadge value={alert.severity} />
              </td>
              <td>{alert.message}</td>
              <td>{alert.recommendation}</td>
              <td>{alert.acknowledged_at ? 'acknowledged' : 'open'}</td>
              <td>
                {!alert.acknowledged_at ? (
                  <button type="button" onClick={() => onAcknowledge?.(alert.id)}>
                    OK
                  </button>
                ) : null}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
