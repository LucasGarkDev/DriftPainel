import { UploadCloud } from 'lucide-react';
import { useRef, useState } from 'react';

interface UploadDropzoneProps {
  label: string;
  role: 'training' | 'current';
  onUpload: (role: 'training' | 'current', file: File) => Promise<void>;
}

export function UploadDropzone({ label, role, onUpload }: UploadDropzoneProps) {
  const inputRef = useRef<HTMLInputElement>(null);
  const [isUploading, setUploading] = useState(false);
  const [fileName, setFileName] = useState<string>();

  async function handleFile(file?: File) {
    if (!file) return;
    setUploading(true);
    try {
      await onUpload(role, file);
      setFileName(file.name);
    } finally {
      setUploading(false);
    }
  }

  return (
    <div
      className="upload-zone"
      onDragOver={(event) => event.preventDefault()}
      onDrop={(event) => {
        event.preventDefault();
        void handleFile(event.dataTransfer.files[0]);
      }}
    >
      <UploadCloud size={24} />
      <strong>{label}</strong>
      <span>{fileName ?? 'CSV ou Parquet'}</span>
      <button type="button" onClick={() => inputRef.current?.click()} disabled={isUploading}>
        {isUploading ? 'Enviando' : 'Selecionar arquivo'}
      </button>
      <input
        ref={inputRef}
        type="file"
        accept=".csv,.parquet"
        onChange={(event) => void handleFile(event.target.files?.[0])}
        hidden
      />
    </div>
  );
}
