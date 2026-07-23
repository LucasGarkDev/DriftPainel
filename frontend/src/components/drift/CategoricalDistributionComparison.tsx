import { Bar, BarChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts';
import type { FeatureDriftResult } from '../../types/drift';

interface CategoryRow {
  value: string;
  frequency: number;
}

export function CategoricalDistributionComparison({ feature }: { feature?: FeatureDriftResult }) {
  const train = (feature?.train_summary_json.top_categories ?? []) as CategoryRow[];
  const current = (feature?.current_summary_json.top_categories ?? []) as CategoryRow[];
  const categories = Array.from(new Set([...train, ...current].map((item) => item.value))).slice(0, 8);
  const data = categories.map((category) => ({
    category,
    treino: train.find((item) => item.value === category)?.frequency ?? 0,
    atual: current.find((item) => item.value === category)?.frequency ?? 0
  }));
  return (
    <section className="chart-panel">
      <h3>Distribuicao categorica</h3>
      <ResponsiveContainer width="100%" height={240}>
        <BarChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="category" />
          <YAxis />
          <Tooltip />
          <Bar dataKey="treino" fill="#2EA98C" />
          <Bar dataKey="atual" fill="#D9902F" />
        </BarChart>
      </ResponsiveContainer>
    </section>
  );
}
