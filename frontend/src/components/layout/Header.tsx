import { Activity, RefreshCcw } from 'lucide-react';
import { useQueryClient } from '@tanstack/react-query';

export function Header() {
  const queryClient = useQueryClient();
  return (
    <header className="topbar">
      <div>
        <p className="eyebrow">Monitoramento de data drift</p>
        <h1>Operacao de modelos</h1>
      </div>
      <div className="topbar-actions">
        <span className="live-indicator">
          <Activity size={16} />
          API-driven
        </span>
        <button className="icon-button" title="Atualizar dados" onClick={() => queryClient.invalidateQueries()}>
          <RefreshCcw size={18} />
        </button>
      </div>
    </header>
  );
}
