import { writeFileSync } from 'node:fs'
import { resolve } from 'node:path'
import type { Plugin, ResolvedConfig } from 'vite'
import { siteHeaders } from './site_headers.ts'

// Cloudflare reads the headers of the site from this file. They name the servers the build talks to.
export function headersPlugin(): Plugin {
  let config: ResolvedConfig
  return {
    name:  'qhawaq-headers',
    apply: 'build',
    configResolved(resolved) {
      config = resolved
    },
    closeBundle() {
      const { VITE_API_URL, VITE_TILES_URL } = config.env
      if (process.env.WORKERS_CI && !(VITE_API_URL && VITE_TILES_URL)) {
        throw new Error('Set VITE_API_URL and VITE_TILES_URL in the build variables of Cloudflare')
      }
      writeFileSync(resolve(config.root, config.build.outDir, '_headers'), siteHeaders([VITE_API_URL, VITE_TILES_URL]))
    },
  }
}
