import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import { FeatureRankingTable } from '../src/components/drift/FeatureRankingTable';
import type { FeatureDriftResult } from '../src/types/drift';

const feature: FeatureDriftResult = {
  id: '1',
  drift_run_id: 'run',
  feature_name: 'income',
  feature_type: 'numeric',
  drift_detected: true,
  severity_score: 82,
  severity_label: 'high',
  statistical_test: 'kolmogorov_smirnov',
  p_value: 0.001,
  distance_metric: 12,
  train_missing_rate: 0,
  current_missing_rate: 0,
  train_summary_json: {},
  current_summary_json: {},
  details_json: {},
  created_at: new Date().toISOString()
};

describe('FeatureRankingTable', () => {
  it('renderiza features', () => {
    render(<FeatureRankingTable features={[feature]} />);
    expect(screen.getByText('income')).toBeInTheDocument();
    expect(screen.getByText('high')).toBeInTheDocument();
  });
});
