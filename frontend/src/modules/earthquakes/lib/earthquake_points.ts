import type { FeatureCollection, Point } from 'geojson'
import type { Earthquake } from '../types/earthquakes.types'

export function earthquakePoints(earthquakes: Earthquake[]): FeatureCollection<Point> {
  return {
    type:     'FeatureCollection',
    features: earthquakes.map(({ code, magnitude, latitude, longitude }) => ({
      type: 'Feature', properties: { code, magnitude: magnitude ?? 0 }, geometry: { type: 'Point', coordinates: [longitude, latitude] },
    })),
  }
}
