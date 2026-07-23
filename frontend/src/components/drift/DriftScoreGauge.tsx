import { Pie, PieChart, ResponsiveContainer } from 'recharts';

export function DriftScoreGauge({ score }: { score?: number | null }) {
  const value = Math.max(0, Math.min(100, score ?? 0));
  const data = [
    { name: 'score', value },
    { name: 'remaining', value: 100 - value }
  ];
  return (
    <section className="gauge-panel">
      <div className="gauge-chart">
        <ResponsiveContainer width="100%" height={180}>
          <PieChart>
            <Pie data={data} startAngle={180} endAngle={0} innerRadius={58} outerRadius={78} dataKey="value" />
          </PieChart>
        </ResponsiveContainer>
        <strong>{value.toFixed(1)}</strong>
      </div>
      <span>Score geral de drift</span>
    </section>
  );
}
