/**
 * Vite and Vitest configuration for the frontend. `npm run build` writes the static site to dist/
 * (no source maps), which scripts/deploy.py uploads to the frontend S3 bucket. Tests run in jsdom, with
 * Node's own web storage off, and every mock is cleared and restored before each test. The dev server
 * listens on port 5173.
 */
import { defineConfig } from 'vitest/config'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  test: {
    environment: 'jsdom',
    clearMocks: true,
    restoreMocks: true,
    // Node.js 25 and newer define their own localStorage global, which is undefined unless --localstorage-file is
    // given, and it hides jsdom's. Turning Node's web storage off lets the tests use jsdom's localStorage.
    execArgv: ['--no-experimental-webstorage'],
  },
  server: {
    port: 5173
  },
  build: {
    outDir: 'dist',
    sourcemap: false
  }
})
