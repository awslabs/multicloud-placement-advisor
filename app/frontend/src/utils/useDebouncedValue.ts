import { useCallback, useEffect, useState } from 'react';

/**
 * A value that follows `value` once it has stopped changing for `delayMs`, so a check shown while typing does not
 * flicker on every keystroke.
 *
 * @param value - The live value.
 * @param delayMs - How long the value has to stay the same before the debounced value follows it.
 * @returns The debounced value, and a function that makes it follow the live value at once.
 */
export const useDebouncedValue = (value: string, delayMs: number): [string, () => void] => {
  const [debounced, setDebounced] = useState(value);

  useEffect(() => {
    const timer = setTimeout(() => setDebounced(value), delayMs);
    return () => clearTimeout(timer);
  }, [value, delayMs]);

  const flush = useCallback(() => setDebounced(value), [value]);
  return [debounced, flush];
};
