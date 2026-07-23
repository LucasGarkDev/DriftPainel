import { api } from './api';
import type { DatasetProfile, DatasetVersion } from '../types/dataset';

export async function listDatasets(projectId: string): Promise<DatasetVersion[]> {
  const response = await api.get<DatasetVersion[]>(`/api/projects/${projectId}/datasets`);
  return response.data;
}

export async function uploadDataset(
  projectId: string,
  role: 'training' | 'current',
  file: File
): Promise<DatasetVersion> {
  const form = new FormData();
  form.append('file', file);
  const endpoint =
    role === 'training'
      ? `/api/projects/${projectId}/datasets/upload-training`
      : `/api/projects/${projectId}/datasets/upload-current`;
  const response = await api.post<DatasetVersion>(endpoint, form, {
    headers: { 'Content-Type': 'multipart/form-data' }
  });
  return response.data;
}

export async function getDatasetProfile(datasetId: string): Promise<DatasetProfile> {
  const response = await api.get<{ profile: DatasetProfile }>(`/api/datasets/${datasetId}/profile`);
  return response.data.profile;
}
