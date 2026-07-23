import { AlertTriangle, CheckCircle2, Radar } from 'lucide-react';
import type { DriftDecision } from '../../types/drift';

export function AlertDecisionCard({ decision }: { decision?: DriftDecision | null }) {
  const normalized = decision ?? 'no_action';
  const Icon = normalized === 'retrain' ? AlertTriangle : normalized === 'monitor' ? Radar : CheckCircle2;
  const label = normalized === 'retrain' ? 'Retreinar' : normalized === 'monitor' ? 'Monitorar' : 'Sem acao critica';
  return (
    <section className={`decision-card ${normalized}`}>
      <Icon size={22} />
      <div>
        <span>Decisao operacional</span>
        <strong>{label}</strong>
      </div>
    </section>
  );
}
