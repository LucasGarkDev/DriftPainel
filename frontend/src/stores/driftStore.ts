import { create } from 'zustand';

interface DriftStore {
  selectedRunId?: string;
  lastJobId?: string;
  setSelectedRunId: (runId?: string) => void;
  setLastJobId: (jobId?: string) => void;
}

export const useDriftStore = create<DriftStore>((set) => ({
  selectedRunId: undefined,
  lastJobId: undefined,
  setSelectedRunId: (runId) => set({ selectedRunId: runId }),
  setLastJobId: (jobId) => set({ lastJobId: jobId })
}));
