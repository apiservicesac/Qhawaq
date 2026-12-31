import type { Feature, FeatureCollection, MultiLineString, Position } from 'geojson'
import type { WindLine } from './wind_lines'

const SHADES = 12

// A line of the map has one strength from end to end, so the parts of the same strength go together.
export function windShapes(lines: WindLine[]): FeatureCollection<MultiLineString, { strength: number }> {
  const shades = Map.groupBy(
    lines.flatMap(({ path, strengths }) => path.slice(1).map((end, index) => ({ part: [path[index], end], shade: Math.round(strengths[index + 1] * SHADES) }))),
    ({ shade }) => shade,
  )
  return {
    type:     'FeatureCollection',
    features: [...shades].filter(([shade]) => shade > 0).map(([shade, parts]): Feature<MultiLineString, { strength: number }> => ({
      type:       'Feature',
      properties: { strength: shade / SHADES },
      geometry:   { type: 'MultiLineString', coordinates: parts.map(({ part }): Position[] => part) },
    })),
  }
}
