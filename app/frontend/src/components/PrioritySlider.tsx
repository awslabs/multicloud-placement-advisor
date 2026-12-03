/**
 * One driver's priority slider on pages/WorkloadContext: the driver's name and description, and a range
 * input over the driver's priority range (drivers.json priorityRange).
 */
import type { FC } from 'react';
import Box from '@cloudscape-design/components/box';
import type { Driver } from '../types';

interface PrioritySliderProps {
  driver: Driver;
  priority: number;
  onPriorityChange: (priority: number) => void;
}

/** Render one driver's name, description and priority slider; `onPriorityChange` receives the new whole number. */
const PrioritySlider: FC<PrioritySliderProps> = ({ driver, priority, onPriorityChange }) => {
  return (
    <div className="priority-slider-card" style={{ padding: '12px 16px', borderRadius: '8px', display: 'flex', alignItems: 'center', gap: '16px' }}>
      <div style={{ flex: '1 1 0', minWidth: 0 }}>
        <Box variant="h4" margin={{ bottom: 'xxxs' }}>{driver.name}</Box>
        <Box variant="small" color="text-body-secondary">{driver.description}</Box>
      </div>
      <div style={{ flex: '0 0 200px', display: 'flex', alignItems: 'center', gap: '12px' }}>
        <input
          type="range"
          min={driver.priorityRange.min}
          max={driver.priorityRange.max}
          value={priority}
          onChange={(e) => onPriorityChange(parseInt(e.target.value))}
          style={{ width: '100%', flex: 1 }}
        />
        <Box variant="h3" color="text-status-info">
          <span style={{ width: '20px', display: 'inline-block', textAlign: 'center' }}>{priority}</span>
        </Box>
      </div>
    </div>
  );
};

export default PrioritySlider;
