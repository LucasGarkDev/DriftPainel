import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import { AlertDecisionCard } from '../src/components/drift/AlertDecisionCard';

describe('AlertDecisionCard', () => {
  it('renderiza decisao monitor', () => {
    render(<AlertDecisionCard decision="monitor" />);
    expect(screen.getByText('Monitorar')).toBeInTheDocument();
  });

  it('renderiza decisao retrain', () => {
    render(<AlertDecisionCard decision="retrain" />);
    expect(screen.getByText('Retreinar')).toBeInTheDocument();
  });
});
