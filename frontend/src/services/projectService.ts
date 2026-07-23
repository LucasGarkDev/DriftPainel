import { api } from './api';
import type { Project, ProjectCreate } from '../types/project';

export async function listProjects(): Promise<Project[]> {
  const response = await api.get<Project[]>('/api/projects');
  return response.data;
}

export async function getProject(projectId: string): Promise<Project> {
  const response = await api.get<Project>(`/api/projects/${projectId}`);
  return response.data;
}

export async function createProject(payload: ProjectCreate): Promise<Project> {
  const response = await api.post<Project>('/api/projects', payload);
  return response.data;
}
