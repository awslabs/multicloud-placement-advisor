/**
 * Light/dark theme state for the whole app.
 *
 * `ThemeProvider` holds the theme, applies it to the Cloudscape components and stores it in `localStorage`
 * under `app-theme`. Dark is the default when nothing is stored. `useTheme` reads it; the top navigation's
 * toggle button calls `toggleTheme`.
 */
import { createContext, useContext, useEffect, useState, ReactNode } from 'react';
import { applyMode, Mode } from '@cloudscape-design/global-styles';

type Theme = 'light' | 'dark';

interface ThemeContextValue {
  theme: Theme;
  toggleTheme: () => void;
}

const ThemeContext = createContext<ThemeContextValue>({
  theme: 'light',
  toggleTheme: () => {},
});

/** Provide the current theme and a toggle to the components below it. */
export function ThemeProvider({ children }: { children: ReactNode }) {
  const [theme, setTheme] = useState<Theme>(() => {
    const stored = localStorage.getItem('app-theme');
    if (stored === 'light' || stored === 'dark') return stored;
    return 'dark';
  });

  useEffect(() => {
    applyMode(theme === 'dark' ? Mode.Dark : Mode.Light);
    localStorage.setItem('app-theme', theme);
  }, [theme]);

  const toggleTheme = () => setTheme((prev) => (prev === 'light' ? 'dark' : 'light'));

  return (
    <ThemeContext.Provider value={{ theme, toggleTheme }}>
      {children}
    </ThemeContext.Provider>
  );
}

/** Return the current theme and the function that switches it. */
export function useTheme() {
  return useContext(ThemeContext);
}
