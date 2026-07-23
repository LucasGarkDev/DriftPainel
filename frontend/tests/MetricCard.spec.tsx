import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import { MetricCard } from '../src/components/shared/MetricCard';

describe('MetricCard', () => {
  it('renderiza titulo e valor', () => {
    render(<MetricCard title="Projetos" value={3} subtitle="ativos" />);
    expect(screen.getByText('Projetos')).toBeInTheDocument();
    expect(screen.getByText('3')).toBeInTheDocument();
  });
});
