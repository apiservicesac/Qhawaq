import { useEffect, useEffectEvent } from 'react'
import { useMap, type MapLayerMouseEvent } from '@vis.gl/react-maplibre'

export function useMarkClick(layerId: string, onChoose: (properties: Record<string, unknown>) => void) {
  const { current: map } = useMap()
  const choose = useEffectEvent((event: MapLayerMouseEvent) => {
    const mark = event.features?.[0]
    if (mark) onChoose(mark.properties)
  })
  useEffect(() => {
    if (!map) return
    const listener = (event: MapLayerMouseEvent) => choose(event)
    map.on('click', layerId, listener)
    return () => { map.off('click', layerId, listener) }
  }, [map, layerId])
}
