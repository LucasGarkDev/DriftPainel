import { useMemo } from 'react';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { useNavigate, useParams } from 'react-router-dom';
import { createDriftRun } from '../services/driftService';
import { listDatasets, uploadDataset } from '../services/datasetService';
import { DatasetProfileCard } from '../components/upload/DatasetProfileCard';
import { UploadDropzone } from '../components/upload/UploadDropzone';
import { EmptyState } from '../components/shared/EmptyState';
import { useDriftStore } from '../stores/driftStore';

export function UploadDatasetsPage() {
  const { projectId = '' } = useParams();
  const navigate = useNavigate();
  const queryClient = useQueryClient();
  const setLastJobId = useDriftStore((state) => state.setLastJobId);
  const datasets = useQuery({ queryKey: ['datasets', projectId], queryFn: () => listDatasets(projectId) });
  const uploadMutation = useMutation({
    mutationFn: ({ role, file }: { role: 'training' | 'current'; file: File }) => uploadDataset(projectId, role, file),
    onSuccess: () => void queryClient.invalidateQueries({ queryKey: ['datasets', projectId] })
  });
  const runMutation = useMutation({
    mutationFn: (payload: Parameters<typeof createDriftRun>[1]) => createDriftRun(projectId, payload),
    onSuccess: (created) => {
      setLastJobId(created.job_id);
      navigate(`/projects/${projectId}/runs/${created.drift_run_id}`);
    }
  });
  const latestTraining = useMemo(
    () => datasets.data?.find((dataset) => dataset.dataset_role === 'training'),
    [datasets.data]
  );
  const latestCurrent = useMemo(
    () => datasets.data?.find((dataset) => dataset.dataset_role === 'current'),
    [datasets.data]
  );

  async function handleUpload(role: 'training' | 'current', file: File) {
    await uploadMutation.mutateAsync({ role, file });
  }

  return (
    <div className="page-stack">
      <div className="upload-grid">
        <UploadDropzone label="Dataset de treino" role="training" onUpload={handleUpload} />
        <UploadDropzone label="Dataset atual" role="current" onUpload={handleUpload} />
      </div>
      <button
        type="button"
        className="primary-action"
        disabled={!latestTraining || !latestCurrent || runMutation.isPending}
        onClick={() =>
          runMutation.mutate({
            training_dataset_version_id: latestTraining!.id,
            current_dataset_version_id: latestCurrent!.id,
            engine: 'custom'
          })
        }
      >
        Iniciar analise de drift
      </button>
      {!datasets.data?.length ? <EmptyState label="Envie datasets para iniciar a analise" /> : null}
      <div className="project-grid">
        {datasets.data?.map((dataset) => <DatasetProfileCard key={dataset.id} dataset={dataset} />)}
      </div>
    </div>
  );
}
