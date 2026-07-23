export function EmptyState({ label = 'Nenhum dado encontrado' }: { label?: string }) {
  return <div className="state-box muted">{label}</div>;
}
