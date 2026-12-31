import { ActivityIcon, CloudIcon, StarIcon } from 'lucide-react'

export const HAZARD_LAYERS = ['gully', 'river_flood', 'wildfire', 'weather'] as const
export const FORECAST_LAYERS = ['temperature', 'precipitation', 'wind', 'rain_week'] as const
export const BASE_LAYERS = [...HAZARD_LAYERS, ...FORECAST_LAYERS] as const
export const OVERLAYS = [
  { id: 'earthquakes',    icon: ActivityIcon, panel: 'earthquakes' },
  { id: 'clouds',         icon: CloudIcon,    panel: null },
  { id: 'natural_events', icon: StarIcon,     panel: null },
] as const
export const PANELS = ['earthquakes', 'zone'] as const
export const NO_OVERLAYS = 'none'

export const MAP_SLOTS = {
  layers:   'map:layers',
  legend:   'map:legend',
  source:   'map:source',
  controls: 'map:controls',
  panel:    'map:panel',
} as const
export const thumbnailSlot = (layer: string) => `map:thumbnail:${layer}`

export const WEATHER_DAYS_LAYER = 'weather_summary'
// The hours of Peru at which the forecast has a value: every three from midnight in London.
export const FORECAST_HOURS = [1, 4, 7, 10, 13, 16, 19, 22]
export const HOURS_IN_DAY = 24

export const COUNTRY_BOX = { west: -81.4, south: -18.4, east: -68.6, north: 0.1 }
export const MAP_LIMITS: [number, number, number, number] = [-99, -27, -53, 9]
export const RELIEF_BOX = { west: -100, south: -28, east: -52, north: 10 }
export const ZOOM = { least: 3.4, most: 13, point: 8, hillshade: 6, provinces: 6.5, districts: 8.5 }

// How far above the middle of a phone's screen the chosen point stays, to show between the legend and its card.
export const PHONE_POINT_SHIFT = -0.16

// Layers that color an area go below this one, so borders and names stay on top.
export const AREAS_ANCHOR = 'departments'
// Images of the sky go below the areas, so their colors stay true.
export const IMAGES_ANCHOR = 'areas'

// The single tile that holds all of Peru.
export const COUNTRY_TILE = { zoom: 4, column: 4, row: 8 }
export const THUMBNAIL = { width: 264, height: 172, center: { latitude: -9.3, longitude: -75.2 }, zoom: 3.12 }

export const MAP_COLORS = {
  light: {
    sea: '#8FA9BF', department: '#33424F', province: '#5A6B7A', outline: '#101820', text: '#151D28', halo: '#FFFFFF',
    relief: { 'raster-opacity': 1, 'raster-brightness-max': 1 }, areas: 1,
  },
  dark: {
    sea: '#16304A', department: '#8FA9C4', province: '#6E8AA8', outline: '#D5E2EF', text: '#EAF1F8', halo: '#0D1622',
    relief: { 'raster-opacity': 0.55, 'raster-brightness-max': 0.3 }, areas: 0.7,
  },
} as const
