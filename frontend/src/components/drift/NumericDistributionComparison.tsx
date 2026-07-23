import { Bar, BarChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';
import type { FeatureDriftResult } from '../../types/drift';

export function NumericDistributionComparison({ feature }: { feature?: FeatureDriftResult }) {
  const trainMean = Number(feature?.train_summary_json.mean ?? 0);
  const currentMean = Number(feature?.current_summary_json.mean ?? 0);
  const data = [
    { metric: 'media', treino: trainMean, atual: currentMean },
    { metric: 'mediana', treino: Number(feature?.train_summary_json.median ?? 0), atual: Number(feature?.current_summary_json.median ?? 0) },
    { metric: 'std', treino: Number(feature?.train_summary_json.std ?? 0), atual: Number(feature?.current_summary_json.std ?? 0) }
  ];
  return (
    <section className="chart-panel">
      <h3>Distribuicao numerica</h3>
      <ResponsiveContainer width="100%" height={240}>
        <BarChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="metric" />
          <YAxis />
          <Tooltip />
          <Bar dataKey="treino" fill="#2EA98C" />
          <Bar dataKey="atual" fill="#D95D50" />
        </BarChart>
      </ResponsiveContainer>
    </section>
  );
}
