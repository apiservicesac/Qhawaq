import { useCallback, useSyncExternalStore } from 'react'
import { useMap } from '@vis.gl/react-maplibre'
import { mapScale, metersPerPixel, type MapScale } from '../lib/map_scale'

export function useMapScale(): MapScale | null {
  const { current: map } = useMap()
  const subscribe = useCallback((onChange: () => void) => {
    map?.on('move', onChange)
    return () => { map?.off('move', onChange) }
  }, [map])
  const metersInPixel = useSyncExternalStore(subscribe, () => map ? metersPerPixel(map.getCenter().lat, map.getZoom()) : 0)
  return metersInPixel > 0 ? mapScale(metersInPixel) : null
}
