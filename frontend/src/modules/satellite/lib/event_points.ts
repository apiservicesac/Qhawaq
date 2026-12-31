import type { FeatureCollection, Point } from 'geojson'
import type { Api } from '@/lib/api.schemas'

export function eventPoints(events: Api<'NaturalEventResponse'>[]): FeatureCollection<Point> {
  return {
    type:     'FeatureCollection',
    features: events.map(({ code, latitude, longitude }) => ({
      type: 'Feature', properties: { code }, geometry: { type: 'Point', coordinates: [longitude, latitude] },
    })),
  }
}
