import { useEffect } from 'react'
import { useMap } from '@vis.gl/react-maplibre'
import { useThemeStore } from '@/stores/theme_store'
import { createDrawing } from '../lib/create_drawing'
import { useZoneStore } from '../stores/zone_store'

export default function ZoneDrawing() {
  const { current: map } = useMap()
  const color = useThemeStore(state => state.theme) === 'dark' ? '#8DBBEC' : '#1F4F8A'
  const draw = useZoneStore(state => state.draw)
  useEffect(() => {
    if (!map) return
    const stop = createDrawing(map.getMap(), color, draw)
    return () => {
      stop()
      draw([])
    }
  }, [map, color, draw])
  return null
}
