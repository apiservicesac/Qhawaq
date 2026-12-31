import { useMapState } from '@/modules/map'
import { useEarthquakes } from '../api/use_earthquakes'

export default function EarthquakesSource() {
  const { overlays } = useMapState()
  const { data = [] } = useEarthquakes()
  if (!overlays.includes('earthquakes')) return null
  return [...new Set(['IGP', ...data.map(({ agency }) => agency)])].map(agency => <span key={agency}>{agency}</span>)
}
