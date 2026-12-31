import type { FeatureCollection, Point } from 'geojson'
import type { Place } from '@/modules/search'

export function labelPoints(places: Place[]): FeatureCollection<Point> {
  return {
    type:     'FeatureCollection',
    features: places.map(({ name, latitude, longitude }) => ({
      type: 'Feature', properties: { name }, geometry: { type: 'Point', coordinates: [longitude, latitude] },
    })),
  }
}
