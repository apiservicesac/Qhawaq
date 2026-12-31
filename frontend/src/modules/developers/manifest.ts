import type { ModuleManifest } from '@/core'

export const manifest: ModuleManifest = {
  name:    'developers',
  depends: ['shell'],
  routes:  [{ path: '/developers', page: () => import('./views/developers') }],
}
