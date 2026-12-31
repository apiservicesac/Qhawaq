import type { Api } from '@/lib/api.schemas'

export type Lookup = Api<'LookupResponse'>
export type PlaceHazard = Api<'HazardResponse'>
export type ForecastStep = Api<'ForecastStepResponse'>
export type PlaceDay = Api<'PlaceDayResponse'>
export type PlaceEvent = Api<'PlaceEventResponse'>
export type Place = Api<'PlaceResponse'>
export type EventFilter = 'all' | 'hazards' | 'earthquakes' | 'weather'
