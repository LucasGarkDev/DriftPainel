interface MetricCardProps {
  title: string;
  value: string | number;
  subtitle?: string;
  status?: 'neutral' | 'good' | 'warning' | 'critical';
}

export function MetricCard({ title, value, subtitle, status = 'neutral' }: MetricCardProps) {
  return (
    <section className={`metric-card ${status}`}>
      <span>{title}</span>
      <strong>{value}</strong>
      {subtitle ? <small>{subtitle}</small> : null}
    </section>
  );
}
