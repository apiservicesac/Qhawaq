import type { ModuleManifest } from '@/core'

export const manifest: ModuleManifest = {
  name:    'place',
  depends: ['map', 'hazards', 'weather', 'satellite', 'downloads'],
  routes:  [{ path: '/place', page: () => import('./views/place_history') }],
}
