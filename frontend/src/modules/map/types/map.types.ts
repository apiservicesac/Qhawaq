import type { BASE_LAYERS, FORECAST_LAYERS, GROUNDS, HAZARD_LAYERS, LIMITS, OVERLAYS, PANELS } from '../lib/constants'

export type HazardLayer = typeof HAZARD_LAYERS[number]
export type ForecastLayer = typeof FORECAST_LAYERS[number]
export type BaseLayer = typeof BASE_LAYERS[number]
export type Overlay = typeof OVERLAYS[number]['id']
export type Panel = typeof PANELS[number]
export type Ground = typeof GROUNDS[number]
export type Limit = typeof LIMITS[number]

export interface MapPoint {
  latitude:  number
  longitude: number
}

// A day, and an hour of it when the layer has a value for each hour.
export interface TimelineStep {
  day:  string
  hour: number | null
}
