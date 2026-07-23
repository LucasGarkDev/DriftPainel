export function LoadingState({ label = 'Carregando dados' }: { label?: string }) {
  return <div className="state-box">{label}</div>;
}
