import path from 'path'
import babel from '@rolldown/plugin-babel'
import tailwindcss from '@tailwindcss/vite'
import react, { reactCompilerPreset } from '@vitejs/plugin-react'
import { defineConfig } from 'vitest/config'
import { headersPlugin } from './build/headers_plugin.ts'

// The tiles give their own address, so they must see the one the browser asked for.
const localServer = (port: number) => ({ target: `http://127.0.0.1:${port}`, changeOrigin: false })

export default defineConfig({
  plugins: [react(), babel({ presets: [reactCompilerPreset()] }), tailwindcss(), headersPlugin()],
  resolve: { alias: { '@': path.resolve(import.meta.dirname, './src') } },
  server: { proxy: { '/v1': localServer(3100), '/tiles': localServer(3101) } },
  build: { chunkSizeWarningLimit: 1200 },
  test: { include: ['src/**/*.test.ts', 'build/**/*.test.ts'] },
})
