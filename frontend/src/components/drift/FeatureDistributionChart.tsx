import type { FeatureDriftResult } from '../../types/drift';
import { CategoricalDistributionComparison } from './CategoricalDistributionComparison';
import { NumericDistributionComparison } from './NumericDistributionComparison';

export function FeatureDistributionChart({ feature }: { feature?: FeatureDriftResult }) {
  if (feature?.feature_type === 'numeric' || feature?.feature_type === 'datetime') {
    return <NumericDistributionComparison feature={feature} />;
  }
  return <CategoricalDistributionComparison feature={feature} />;
}
