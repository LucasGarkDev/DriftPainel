import { render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';
import { UploadDropzone } from '../src/components/upload/UploadDropzone';

describe('UploadDropzone', () => {
  it('renderiza area de upload', () => {
    render(<UploadDropzone label="Dataset de treino" role="training" onUpload={vi.fn()} />);
    expect(screen.getByText('Dataset de treino')).toBeInTheDocument();
    expect(screen.getByText('Selecionar arquivo')).toBeInTheDocument();
  });
});
