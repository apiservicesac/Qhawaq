import { lazy, Suspense } from 'react'
import { useMapState } from '@/modules/map'
import { useZoneStore } from '../stores/zone_store'

const ZoneDrawing = lazy(() => import('./zone_drawing'))

export default function ZoneLayer() {
  const { panel } = useMapState()
  const attempt = useZoneStore(state => state.attempt)
  return panel === 'zone' ? <Suspense><ZoneDrawing key={attempt} /></Suspense> : null
}
