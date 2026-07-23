export function DriftSeverityBadge({ label }: { label: string }) {
  return <span className={`severity-badge ${label}`}>{label}</span>;
}
