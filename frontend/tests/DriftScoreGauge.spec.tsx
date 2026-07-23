import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import { DriftScoreGauge } from '../src/components/drift/DriftScoreGauge';

describe('DriftScoreGauge', () => {
  it('renderiza score', () => {
    render(<DriftScoreGauge score={42.4} />);
    expect(screen.getByText('42.4')).toBeInTheDocument();
  });
});
