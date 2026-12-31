import { useEffect, useState } from 'react'
import { useMap, type MapLayerMouseEvent } from '@vis.gl/react-maplibre'
import type { MapPoint } from '../types/map.types'

export function useCursorPoint(): MapPoint | null {
  const { current: map } = useMap()
  const [point, setPoint] = useState<MapPoint | null>(null)
  useEffect(() => {
    if (!map) return
    const follow = ({ lngLat }: MapLayerMouseEvent) => setPoint({ latitude: lngLat.lat, longitude: lngLat.lng })
    const forget = () => setPoint(null)
    map.on('mousemove', follow)
    map.on('mouseout', forget)
    return () => {
      map.off('mousemove', follow)
      map.off('mouseout', forget)
    }
  }, [map])
  return point
}
