import { create } from 'zustand';

interface ProjectStore {
  selectedProjectId?: string;
  setSelectedProjectId: (projectId?: string) => void;
}

export const useProjectStore = create<ProjectStore>((set) => ({
  selectedProjectId: undefined,
  setSelectedProjectId: (projectId) => set({ selectedProjectId: projectId })
}));
