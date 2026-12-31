import { useEffect } from 'react'
import { useLocation } from 'react-router-dom'
import { useMap } from '@vis.gl/react-maplibre'
import { useIsPhone } from '@/hooks/use_is_phone'
import { PHONE_POINT_SHIFT, ZOOM } from '../lib/constants'
import { useMapState } from './use_map_state'

// The search asks the map to go to what it found; a click leaves it where it is,
// except on a phone, where the card would cover the point.
export function useFocusPoint() {
  const { current: map } = useMap()
  const isPhone = useIsPhone()
  const { key, state } = useLocation()
  const { point } = useMapState()
  const { latitude, longitude } = point ?? {}
  const wanted = (state as { focus?: boolean } | null)?.focus === true
  useEffect(() => {
    if (!map || (!wanted && !isPhone) || latitude === undefined || longitude === undefined) return
    map.easeTo({
      center: [longitude, latitude],
      zoom:   wanted ? Math.max(map.getZoom(), ZOOM.point) : map.getZoom(),
      offset: [0, isPhone ? window.innerHeight * PHONE_POINT_SHIFT : 0],
    })
  }, [map, isPhone, wanted, key, latitude, longitude])
}
