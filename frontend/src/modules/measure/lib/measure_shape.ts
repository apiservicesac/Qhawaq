import type { Feature, FeatureCollection, Position } from 'geojson'
import type { MeasureMode } from '../types/measure.types'
import { FEWEST_POINTS } from './constants'
import { closed } from './geodesy'

const feature = (geometry: Feature['geometry']): Feature => ({ type: 'Feature', properties: {}, geometry })

export function measureShape(points: Position[], mode: MeasureMode): FeatureCollection {
  const isClosed = mode === 'area' && points.length >= FEWEST_POINTS.area
  const line = isClosed ? closed(points) : points
  return {
    type:     'FeatureCollection',
    features: [
      ...(isClosed ? [feature({ type: 'Polygon', coordinates: [line] })] : []),
      ...(line.length > 1 ? [feature({ type: 'LineString', coordinates: line })] : []),
      ...points.map(coordinates => feature({ type: 'Point', coordinates })),
    ],
  }
}
