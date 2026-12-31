import type { EventFilter, PlaceEvent } from '../types/place.types'

export const DAYS_AHEAD = 6
export const RAIN_BAR = { height: 46, least: 2 }
export const HISTORY_DAYS = 366

export const EVENT_FILTERS: Record<EventFilter, readonly PlaceEvent['kind'][]> = {
  all:         ['river_flood', 'gully', 'wildfire', 'weather', 'natural_event', 'earthquake', 'heavy_rain'],
  hazards:     ['river_flood', 'gully', 'wildfire', 'weather', 'natural_event'],
  earthquakes: ['earthquake'],
  weather:     ['heavy_rain'],
}
