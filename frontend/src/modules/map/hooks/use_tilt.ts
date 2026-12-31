import { useMap } from '@vis.gl/react-maplibre'
import { TILT } from '../lib/constants'
import { useMapState } from './use_map_state'

// From far away the mountains look flat, so the first look in 3D comes closer.
export function useTilt() {
  const { current: map } = useMap()
  const { isTilted, tilt } = useMapState()
  return () => {
    tilt(!isTilted)
    if (isTilted) map?.easeTo({ pitch: 0, bearing: 0 })
    else map?.easeTo({ pitch: TILT.pitch, bearing: TILT.bearing, zoom: Math.max(map.getZoom(), TILT.zoom) })
  }
}
