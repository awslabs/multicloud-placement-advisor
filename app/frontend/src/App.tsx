/**
 * Application shell: the top navigation bar, the page routes and the providers every page shares.
 *
 * `App` wraps everything in the theme provider (light/dark mode) and the explanations provider (InfoTip text
 * from the backend). `AppContent` defines one route per page, from Home through the assessment flow to Results,
 * plus the Config page and its read-only `/config/report` view.
 */
import { BrowserRouter, Routes, Route, useNavigate, useLocation } from 'react-router-dom';
import TopNavigation from '@cloudscape-design/components/top-navigation';
import AppLayout from '@cloudscape-design/components/app-layout';
import { confirmDiscardUnsaved } from './utils/unsavedGuard';
import Home from './pages/Home';
import { WorkloadContext } from './pages/WorkloadContext';
import Assessment from './pages/Assessment';
import Results from './pages/Results';
import ReviewAdjust from './pages/ReviewAdjust';
import UploadReview from './pages/UploadReview';
import Config from './pages/Config';
import { ThemeProvider, useTheme } from './ThemeContext';
import { authEnabled } from './auth/AuthGate';

/** Render the top navigation and the routed page. Must sit inside `BrowserRouter`. */
function AppContent() {
  const navigate = useNavigate();
  const location = useLocation();
  const { theme, toggleTheme } = useTheme();

  const handleLogout = () => {
    const env = (import.meta as any).env || {};
    const clientId = env.VITE_COGNITO_CLIENT_ID;
    const domain = env.VITE_COGNITO_DOMAIN;
    sessionStorage.clear();
    localStorage.clear();
    if (domain && clientId) {
      const logoutUri = encodeURIComponent(window.location.origin + '/');
      window.location.href = `${domain}/logout?client_id=${clientId}&logout_uri=${logoutUri}`;
    } else {
      // Without a Cognito hosted UI domain there is no logout endpoint. Storage is already cleared, so
      // reloading the home page drops the sign-in state.
      window.location.href = '/';
    }
  };

  const utilities: any[] = [
    {
      type: 'button',
      iconName: theme === 'dark' ? 'view-full' : 'view-horizontal',
      text: theme === 'dark' ? 'Light Mode' : 'Dark Mode',
      onClick: toggleTheme,
    },
    {
      type: 'button',
      iconName: 'settings',
      text: 'Configure Model',
      onClick: () => navigate('/config'),
    },
  ];

  if (authEnabled) {
    utilities.push({
      type: 'button',
      iconName: 'external',
      text: 'Logout',
      onClick: handleLogout,
    });
  }

  return (
    <>
      <TopNavigation
        identity={{
          href: '/',
          title: 'Multicloud Placement Advisor',
          onFollow: (e) => { e.preventDefault(); if (confirmDiscardUnsaved()) navigate('/'); }
        }}
        utilities={utilities}
      />
      <AppLayout
        content={
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/workload-context" element={<WorkloadContext />} />
            <Route path="/upload-review" element={<UploadReview />} />
            <Route path="/assessment" element={<Assessment />} />
            <Route path="/review" element={<ReviewAdjust />} />
            <Route path="/results" element={<Results />} />
            <Route path="/config" element={<Config />} />
            <Route path="/config/report" element={<Config readonly />} />
          </Routes>
        }
        navigationHide={true}
        toolsHide={true}
        headerSelector="#h"
        key={location.pathname}
      />
    </>
  );
}

import { ExplanationsProvider } from './components/ExplanationsProvider';

/** Root component: shared providers around the router. */
function App() {
  return (
    <ThemeProvider>
      <ExplanationsProvider>
        <BrowserRouter>
          <AppContent />
        </BrowserRouter>
      </ExplanationsProvider>
    </ThemeProvider>
  );
}

export default App;
