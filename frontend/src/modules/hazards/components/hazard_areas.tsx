import { Layer, Source } from '@vis.gl/react-maplibre'
import { AREAS_ANCHOR, MAP_COLORS } from '@/modules/map'
import { useThemeStore } from '@/stores/theme_store'
import { useLegend } from '../hooks/use_legend'
import { HAZARD_TILES_LAYER } from '../lib/constants'
import { hazardTilesAddress } from '../lib/hazard_tiles'
import { levelPaint } from '../lib/level_color'
import type { HazardKind } from '../types/hazards.types'

export default function HazardAreas({ kind, day }: { kind: HazardKind; day: string }) {
  const legend = useLegend(kind)
  const theme = useThemeStore(state => state.theme)
  if (legend.length === 0) return null
  return (
    <Source id="hazards" type="vector" tiles={[hazardTilesAddress(kind, day)]} maxzoom={12}>
      <Layer id="hazards" type="fill" source-layer={HAZARD_TILES_LAYER} beforeId={AREAS_ANCHOR}
        paint={{ 'fill-color': levelPaint(legend), 'fill-opacity': MAP_COLORS[theme].areas, 'fill-antialias': false }} />
    </Source>
  )
}
