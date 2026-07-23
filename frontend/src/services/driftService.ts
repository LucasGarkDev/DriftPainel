import { api } from './api';
import type {
  DriftDecisionRead,
  DriftRun,
  DriftRunCreate,
  DriftRunCreated,
  FeatureDriftResult
} from '../types/drift';

export async function createDriftRun(projectId: string, payload: DriftRunCreate): Promise<DriftRunCreated> {
  const response = await api.post<DriftRunCreated>(`/api/projects/${projectId}/drift-runs`, payload);
  return response.data;
}

export async function listDriftRuns(projectId: string): Promise<DriftRun[]> {
  const response = await api.get<DriftRun[]>(`/api/projects/${projectId}/drift-runs`);
  return response.data;
}

export async function getDriftRun(runId: string): Promise<DriftRun> {
  const response = await api.get<DriftRun>(`/api/drift-runs/${runId}`);
  return response.data;
}

export async function getFeatureRanking(runId: string): Promise<FeatureDriftResult[]> {
  const response = await api.get<FeatureDriftResult[]>(`/api/drift-runs/${runId}/ranking`);
  return response.data;
}

export async function getDriftDecision(runId: string): Promise<DriftDecisionRead> {
  const response = await api.get<DriftDecisionRead>(`/api/drift-runs/${runId}/decision`);
  return response.data;
}
