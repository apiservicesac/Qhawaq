import type { FeatureCollection, Polygon } from 'geojson'
import { cellToBoundary } from 'h3-js'
import type { Painted } from '../types/weather.types'
import type { HexagonValue } from './hexagon_values'
import { rampColor } from './ramp'

export function hexagonShapes(hexagons: HexagonValue[], painted: Painted): FeatureCollection<Polygon, { color: string }> {
  return {
    type:     'FeatureCollection',
    features: hexagons.map(({ cell, value }) => {
      const [red, green, blue, alpha] = rampColor(painted, value)
      return {
        type:       'Feature',
        properties: { color: `rgba(${red}, ${green}, ${blue}, ${(alpha / 255).toFixed(3)})` },
        geometry:   { type: 'Polygon', coordinates: [cellToBoundary(cell, true)] },
      }
    }),
  }
}
