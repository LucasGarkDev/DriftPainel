import { api } from './api';
import type { DriftAlert } from '../types/alert';

export async function listAlerts(projectId: string): Promise<DriftAlert[]> {
  const response = await api.get<DriftAlert[]>(`/api/projects/${projectId}/alerts`);
  return response.data;
}

export async function acknowledgeAlert(alertId: string): Promise<DriftAlert> {
  const response = await api.post<DriftAlert>(`/api/alerts/${alertId}/acknowledge`);
  return response.data;
}
