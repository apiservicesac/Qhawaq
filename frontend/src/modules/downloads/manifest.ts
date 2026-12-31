import type { ModuleManifest } from '@/core'

export const manifest: ModuleManifest = {
  name:    'downloads',
  depends: ['shell', 'search', 'hazards'],
  routes:  [{ path: '/downloads', page: () => import('./views/downloads') }],
}
