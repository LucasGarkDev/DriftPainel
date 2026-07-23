import { describe, expect, it, vi } from 'vitest';
import { api } from '../src/services/api';
import { uploadDataset } from '../src/services/datasetService';

describe('datasetService', () => {
  it('monta upload corretamente', async () => {
    const spy = vi.spyOn(api, 'post').mockResolvedValueOnce({ data: { id: 'dataset' } });
    const file = new File(['a,b\n1,2\n'], 'train.csv', { type: 'text/csv' });
    await uploadDataset('project', 'training', file);
    expect(spy).toHaveBeenCalledWith(
      '/api/projects/project/datasets/upload-training',
      expect.any(FormData),
      expect.objectContaining({ headers: { 'Content-Type': 'multipart/form-data' } })
    );
  });
});
