import axios from 'axios';

export const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000',
  timeout: 30000
});

export function apiErrorMessage(error: unknown): string {
  if (axios.isAxiosError(error)) {
    const data = error.response?.data as { error?: { message?: string; details?: string } } | undefined;
    return data?.error?.details ?? data?.error?.message ?? error.message;
  }
  return error instanceof Error ? error.message : 'Erro inesperado';
}
