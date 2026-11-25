/**
 * Vite and Vitest configuration for the frontend. `npm run build` writes the static site to dist/
 * (no source maps), which scripts/deploy.py uploads to the frontend S3 bucket. Tests run in jsdom, and every
 * mock is cleared and restored before each test. The dev server listens on port 5173.
 */
import { defineConfig } from 'vitest/config'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  test: {
    environment: 'jsdom',
    clearMocks: true,
    restoreMocks: true,
  },
  server: {
    port: 5173
  },
  build: {
    outDir: 'dist',
    sourcemap: false
  }
})
