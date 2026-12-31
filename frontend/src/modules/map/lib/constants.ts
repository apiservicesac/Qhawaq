import { ActivityIcon, CloudIcon, StarIcon } from 'lucide-react'
import type { Panel } from '../types/map.types'

export const HAZARD_LAYERS = ['gully', 'river_flood', 'wildfire', 'weather'] as const
export const FORECAST_LAYERS = ['temperature', 'precipitation', 'wind', 'rain_week'] as const
export const BASE_LAYERS = [...HAZARD_LAYERS, ...FORECAST_LAYERS] as const
export const OVERLAYS = [
  { id: 'earthquakes',    icon: ActivityIcon, panel: 'earthquakes' },
  { id: 'clouds',         icon: CloudIcon,    panel: null },
  { id: 'natural_events', icon: StarIcon,     panel: null },
] as const
export const PANELS = ['earthquakes', 'zone', 'measure'] as const
// With these open, a click on the map puts a corner instead of choosing a place.
export const DRAWING_PANELS: readonly Panel[] = ['zone', 'measure']
export const NO_OVERLAYS = 'none'

export const MAP_SLOTS = {
  layers:   'map:layers',
  legend:   'map:legend',
  source:   'map:source',
  controls: 'map:controls',
  panel:    'map:panel',
  card:     'map:card',
} as const
export const thumbnailSlot = (layer: string) => `map:thumbnail:${layer}`

export const WEATHER_DAYS_LAYER = 'weather_summary'
// The hours of Peru at which the forecast has a value: every three from midnight in London.
export const FORECAST_HOURS = [1, 4, 7, 10, 13, 16, 19, 22]
export const HOURS_IN_DAY = 24

export const COUNTRY_BOX = { west: -81.4, south: -18.4, east: -68.6, north: 0.1 }
export const MAP_LIMITS: [number, number, number, number] = [-99, -27, -53, 9]
export const RELIEF_BOX = { west: -100, south: -28, east: -52, north: 10 }
export const ZOOM = { least: 3.4, point: 8, hillshade: 6, provinces: 5.6, districts: 7.2, province_names: 6.9, last_department_names: 7.5 }

// What the map is drawn on, and the closest zoom at which each one still looks sharp.
export const GROUNDS = ['relief', 'satellite', 'streets'] as const
export const CLOSEST_ZOOM = { relief: 13, satellite: 14.5, streets: 17 } as const
export const SATELLITE_TILES = 'https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg'
export const STREETS_TILES = 'https://tiles.openfreemap.org/planet'
export const GROUND_CREDITS = {
  // The words that EOX asks for.
  satellite: [
    { name: 'EOxCloudless', url: 'https://cloudless.eox.at' },
    { name: 'EOX IT Services GmbH (Contains modified Copernicus Sentinel data 2016)', url: 'https://eox.at' },
    { name: 'CC BY 4.0', url: 'https://creativecommons.org/licenses/by/4.0/' },
  ],
  streets:   [
    { name: 'OpenFreeMap', url: 'https://openfreemap.org' }, { name: 'OpenMapTiles', url: 'https://www.openmaptiles.org' },
    { name: 'OpenStreetMap', url: 'https://www.openstreetmap.org/copyright' },
  ],
} as const

// The borders people can hide. Each one is the name of its layer.
export const LIMITS = ['departments', 'provinces', 'districts'] as const
export const NO_LIMITS = 'none'

export const TILTED_VIEW = '3d'
export const TILT = { pitch: 60, bearing: -20, zoom: 7.4 }
export const STEEPEST_PITCH = 75
export const TERRAIN = { source: 'volume', exaggeration: 1.6 }
export const COUNTRY_PADDING = 24

export const SCALE_PIXELS = 110
export const EQUATOR_METERS = 40_075_016.686
export const WORLD_PIXELS = 512
export const SOURCE_NOTE = 'source_note'

// How far above the middle of a phone's screen the chosen point stays, to show between the legend and its card.
export const PHONE_POINT_SHIFT = -0.16

// Layers that color an area go below this one, so borders and names stay on top.
export const AREAS_ANCHOR = 'departments'
// Images of the sky go below the areas, so their colors stay true.
export const IMAGES_ANCHOR = 'areas'
// The satellite and the streets go below the images of the sky.
export const GROUND_ANCHOR = 'ground'

// The single tile that holds all of Peru.
export const COUNTRY_TILE = { zoom: 4, column: 4, row: 8 }
export const THUMBNAIL = { width: 264, height: 172, center: { latitude: -9.3, longitude: -75.2 }, zoom: 3.12 }

export const MAP_COLORS = {
  light: {
    sea: '#8FA9BF', department: '#22303D', province: '#22303D', outline: '#101820', text: '#151D28', halo: '#FFFFFF',
    relief: { 'raster-opacity': 1, 'raster-brightness-max': 1 }, areas: 1,
  },
  dark: {
    sea: '#16304A', department: '#8FA9C4', province: '#6E8AA8', outline: '#D5E2EF', text: '#EAF1F8', halo: '#0D1622',
    relief: { 'raster-opacity': 0.55, 'raster-brightness-max': 0.3 }, areas: 0.7,
  },
} as const
