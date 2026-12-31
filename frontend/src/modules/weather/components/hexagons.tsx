import { useMemo } from 'react'
import { Layer, Source } from '@vis.gl/react-maplibre'
import { AREAS_ANCHOR } from '@/modules/map'
import { hexagonShapes } from '../lib/hexagon_shapes'
import type { HexagonValue } from '../lib/hexagon_values'
import type { Painted } from '../types/weather.types'

export default function Hexagons({ hexagons, painted }: { hexagons: HexagonValue[]; painted: Painted }) {
  const shapes = useMemo(() => hexagonShapes(hexagons, painted), [hexagons, painted])
  return (
    <Source id="hexagons" type="geojson" data={shapes}>
      <Layer id="hexagons" type="fill" beforeId={AREAS_ANCHOR}
        paint={{ 'fill-color': ['to-color', ['get', 'color']], 'fill-outline-color': 'rgba(255, 255, 255, 0.24)' }} />
    </Source>
  )
}
