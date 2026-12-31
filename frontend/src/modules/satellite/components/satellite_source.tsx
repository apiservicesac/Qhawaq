import { useMapState } from '@/modules/map'

export default function SatelliteSource() {
  const { overlays } = useMapState()
  return overlays.includes('clouds') || overlays.includes('natural_events') ? <span>NASA</span> : null
}
