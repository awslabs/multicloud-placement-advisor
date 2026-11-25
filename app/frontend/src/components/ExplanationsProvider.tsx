/**
 * Loads the InfoTip explanations once, from GET /api/v1/config/explanations (the explanations.json
 * config document), and shares them through React context. App wraps the whole app in
 * ExplanationsProvider; InfoTip reads the texts with useExplanations.
 */
import { createContext, useContext, useEffect, useState, type ReactNode } from 'react';
import { getExplanations } from '../api/client';

const ExplanationsContext = createContext<Record<string, string>>({});

/** The explanation texts keyed by explanation id; empty until they load or if loading fails. */
export const useExplanations = () => useContext(ExplanationsContext);

/** Fetches the explanations on mount and provides them to `children`. */
export function ExplanationsProvider({ children }: { children: ReactNode }) {
  const [explanations, setExplanations] = useState<Record<string, string>>({});

  useEffect(() => {
    getExplanations()
      .then(setExplanations)
      .catch(() => {}); // On failure the map stays empty and InfoTips without their own text show nothing.
  }, []);

  return (
    <ExplanationsContext.Provider value={explanations}>
      {children}
    </ExplanationsContext.Provider>
  );
}
