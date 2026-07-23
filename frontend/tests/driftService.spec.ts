import { describe, expect, it, vi } from 'vitest';
import { api } from '../src/services/api';
import { createDriftRun, getFeatureRanking } from '../src/services/driftService';

describe('driftService', () => {
  it('chama endpoints de drift', async () => {
    const postSpy = vi.spyOn(api, 'post').mockResolvedValueOnce({ data: { drift_run_id: 'run', job_id: 'job', status: 'pending' } });
    const getSpy = vi.spyOn(api, 'get').mockResolvedValueOnce({ data: [] });
    await createDriftRun('project', {
      training_dataset_version_id: 'train',
      current_dataset_version_id: 'current',
      engine: 'custom'
    });
    await getFeatureRanking('run');
    expect(postSpy).toHaveBeenCalledWith('/api/projects/project/drift-runs', expect.any(Object));
    expect(getSpy).toHaveBeenCalledWith('/api/drift-runs/run/ranking');
  });
});
