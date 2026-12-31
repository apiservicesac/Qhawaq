import type { ModuleManifest } from '@/core'

export const manifest: ModuleManifest = {
  name:    'map',
  depends: ['shell', 'search'],
  routes:  [{ path: '/', page: () => import('./views/map') }],
}
