import { Download } from 'lucide-react';
import { reportUrl } from '../../services/reportService';
import type { ReportType } from '../../types/report';

const types: ReportType[] = ['html', 'markdown', 'json'];

export function ReportDownloadCard({ runId }: { runId?: string }) {
  return (
    <section className="download-card">
      <div>
        <strong>Relatorios</strong>
        <span>HTML, Markdown e JSON versionados</span>
      </div>
      <div className="download-actions">
        {types.map((type) => (
          <a key={type} className={!runId ? 'disabled' : ''} href={runId ? reportUrl(runId, type) : '#'} download>
            <Download size={16} />
            {type}
          </a>
        ))}
      </div>
    </section>
  );
}
