import { defineConfig, devices } from '@playwright/test'

const PORT = 3111
const SOFTWARE_GRAPHICS = ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']

export default defineConfig({
  testDir:       'e2e',
  fullyParallel: true,
  // Each browser draws its maps without a graphics card, and the machines of GitHub are small.
  workers:       process.env.CI ? 2 : 3,
  timeout:       60_000,
  expect:        { timeout: 20_000 },
  forbidOnly:    Boolean(process.env.CI),
  reporter:      'list',
  use: {
    baseURL:       `http://127.0.0.1:${PORT}`,
    locale:        'es-PE',
    timezoneId:    'America/Lima',
    launchOptions: { args: SOFTWARE_GRAPHICS },
    trace:         'retain-on-failure',
  },
  projects: [
    { name: 'desktop', testIgnore: '**/phone.spec.ts', use: { ...devices['Desktop Chrome'], viewport: { width: 1440, height: 900 } } },
    { name: 'phone', testMatch: '**/phone.spec.ts', use: { ...devices['Pixel 7'], viewport: { width: 390, height: 844 } } },
  ],
  webServer: { command: `npx vite preview --host 127.0.0.1 --port ${PORT} --strictPort`, port: PORT, reuseExistingServer: false },
})
