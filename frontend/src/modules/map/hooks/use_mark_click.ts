import { useEffect, useEffectEvent } from 'react'
import { useMap, type MapLayerMouseEvent } from '@vis.gl/react-maplibre'
import { DRAWING_PANELS } from '../lib/constants'
import { useMapState } from './use_map_state'

export function useMarkClick(layerId: string, onChoose: (properties: Record<string, unknown>) => void) {
  const { current: map } = useMap()
  const { panel } = useMapState()
  const choose = useEffectEvent((event: MapLayerMouseEvent) => {
    if (panel !== null && DRAWING_PANELS.includes(panel)) return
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
