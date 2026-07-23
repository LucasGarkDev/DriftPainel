import { api } from './api';
import type { AnalysisJob } from '../types/job';

export async function getJobStatus(jobId: string): Promise<AnalysisJob> {
  const response = await api.get<AnalysisJob>(`/api/jobs/${jobId}/status`);
  return response.data;
}
