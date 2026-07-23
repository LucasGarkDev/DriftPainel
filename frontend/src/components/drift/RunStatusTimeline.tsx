import type { DriftStatus } from '../../types/drift';

const steps: DriftStatus[] = ['pending', 'running', 'success', 'failed'];

export function RunStatusTimeline({ status }: { status: DriftStatus }) {
  const activeIndex = steps.indexOf(status);
  return (
    <div className="timeline">
      {steps.map((step, index) => (
        <span key={step} className={index <= activeIndex ? `active ${status === 'failed' ? 'failed' : ''}` : ''}>
          {step}
        </span>
      ))}
    </div>
  );
}
