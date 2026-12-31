import { useCallback, useSyncExternalStore } from 'react'
import { useMap } from '@vis.gl/react-maplibre'

export function useBearing(): number {
  const { current: map } = useMap()
  const subscribe = useCallback((onChange: () => void) => {
    map?.on('rotate', onChange)
    return () => { map?.off('rotate', onChange) }
  }, [map])
  return useSyncExternalStore(subscribe, () => map?.getBearing() ?? 0)
}
