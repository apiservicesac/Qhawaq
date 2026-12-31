import { H3HexagonLayer } from '@deck.gl/geo-layers'
import type { MapLibreLayerProps } from '@deck.gl/maplibre'
import { AREAS_ANCHOR } from '@/modules/map'
import type { HexagonValue } from '../lib/hexagon_values'
import { rampColor } from '../lib/ramp'
import type { Painted } from '../types/weather.types'
import DeckLayers from './deck_layers'

export default function Hexagons({ hexagons, painted }: { hexagons: HexagonValue[]; painted: Painted }) {
  return (
    <DeckLayers layers={[
      new H3HexagonLayer<HexagonValue, MapLibreLayerProps>({
        id: 'hexagons', data: hexagons, getHexagon: ({ cell }) => cell, getFillColor: ({ value }) => rampColor(painted, value),
        extruded: false, stroked: true, getLineColor: [255, 255, 255, 60], lineWidthUnits: 'pixels', getLineWidth: 0.5,
        updateTriggers: { getFillColor: painted }, beforeId: AREAS_ANCHOR,
      }),
    ]} />
  )
}
