import { api } from './api';
import type { ReportType } from '../types/report';

export function reportUrl(runId: string, type: ReportType): string {
  const baseURL = api.defaults.baseURL ?? '';
  return `${baseURL}/api/drift-runs/${runId}/report/${type}`;
}

export async function getJsonReport(runId: string): Promise<Record<string, unknown>> {
  const response = await api.get<Record<string, unknown>>(`/api/drift-runs/${runId}/report/json`);
  return response.data;
}
