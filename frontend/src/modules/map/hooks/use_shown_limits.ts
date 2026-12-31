import { useEffect } from 'react'
import { useMap } from '@vis.gl/react-maplibre'
import { LIMITS } from '../lib/constants'
import { useMapState } from './use_map_state'

// Again after each new style, which arrives with every border shown.
export function useShownLimits() {
  const { current: map } = useMap()
  const { limits } = useMapState()
  const shown = limits.join()
  useEffect(() => {
    const drawn = map?.getMap()
    if (!drawn) return
    const apply = () => {
      for (const limit of LIMITS) {
        const visibility = shown.split(',').includes(limit) ? 'visible' : 'none'
        if (drawn.getLayer(limit) && (drawn.getLayoutProperty(limit, 'visibility') ?? 'visible') !== visibility) {
          drawn.setLayoutProperty(limit, 'visibility', visibility)
        }
      }
    }
    apply()
    drawn.on('styledata', apply)
    return () => { drawn.off('styledata', apply) }
  }, [map, shown])
}
