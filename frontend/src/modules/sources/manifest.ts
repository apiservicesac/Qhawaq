import type { ModuleManifest } from '@/core'

export const manifest: ModuleManifest = {
  name:    'sources',
  depends: ['shell'],
  routes:  [{ path: '/sources', page: () => import('./views/sources') }],
}
