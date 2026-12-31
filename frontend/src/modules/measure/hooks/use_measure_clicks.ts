import { useEffect } from 'react'
import { useMap, type MapLayerMouseEvent } from '@vis.gl/react-maplibre'
import { useMeasureStore } from '../stores/measure_store'

export function useMeasureClicks() {
  const { current: map } = useMap()
  const add = useMeasureStore(state => state.add)
  const clear = useMeasureStore(state => state.clear)
  useEffect(() => {
    if (!map) return
    const onClick = ({ lngLat }: MapLayerMouseEvent) => add([lngLat.lng, lngLat.lat])
    map.on('click', onClick)
    return () => {
      map.off('click', onClick)
      clear()
    }
  }, [map, add, clear])
}
