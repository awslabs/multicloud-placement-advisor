/**
 * Browser entry point: mounts the app into the `#root` element, behind the sign-in gate, and loads the global
 * Cloudscape and app styles.
 */
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
import { AuthGate } from './auth/AuthGate'
import '@cloudscape-design/global-styles/index.css'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <AuthGate>
      <App />
    </AuthGate>
  </React.StrictMode>,
)
