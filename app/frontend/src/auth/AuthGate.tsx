/**
 * Optional Cognito sign-in for the whole app.
 *
 * Sign-in is on only when the build has `VITE_COGNITO_CLIENT_ID` and `VITE_COGNITO_ISSUER`. `AuthGate` then
 * requires an OpenID Connect (OIDC) sign-in before rendering the app. `authEnabled` tells other modules
 * (the top navigation's Logout button) whether sign-in is on.
 */
import React from 'react';
import { AuthProvider, useAuth } from 'react-oidc-context';

// scripts/deploy.py sets these at build time from the stack's Cognito outputs when the stack has sign-in on.
// When they are absent, AuthGate renders the app directly and nothing here runs.
const env = (import.meta as any).env || {};
const clientId: string | undefined = env.VITE_COGNITO_CLIENT_ID;
const issuer: string | undefined = env.VITE_COGNITO_ISSUER;
export const authEnabled = !!(clientId && issuer);

const oidcConfig = {
  authority: issuer as string,
  client_id: clientId as string,
  redirect_uri: window.location.origin + '/',
  post_logout_redirect_uri: window.location.origin + '/',
  response_type: 'code',            // Authorization Code + PKCE (public SPA client)
  scope: 'openid email profile',
  onSigninCallback: () => {
    // Remove ?code=&state= from the address bar once the sign-in redirect has completed.
    window.history.replaceState({}, document.title, window.location.pathname);
  },
};

// Show sign-in progress or errors, start the sign-in redirect, or render the app once signed in.
const Gate: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const auth = useAuth();
  if (auth.isLoading) return <div style={{ padding: 24 }}>Signing in…</div>;
  if (auth.error) {
    return (
      <div style={{ padding: 24 }}>
        Authentication error: {auth.error.message}{' '}
        <button onClick={() => auth.signinRedirect()}>Retry sign in</button>
      </div>
    );
  }
  if (!auth.isAuthenticated) {
    void auth.signinRedirect();
    return <div style={{ padding: 24 }}>Redirecting to sign in…</div>;
  }
  return <>{children}</>;
};

/** Require Cognito sign-in when the build has the `VITE_COGNITO_*` variables; otherwise render children as they are. */
export const AuthGate: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  if (!authEnabled) return <>{children}</>;
  return (
    <AuthProvider {...oidcConfig}>
      <Gate>{children}</Gate>
    </AuthProvider>
  );
};
