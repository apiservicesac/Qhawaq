import type { ExpressionSpecification, StyleSpecification } from 'maplibre-gl'
import { env } from '@/config/env'
import type { Theme } from '@/stores/theme_store'
import { GROUND_ANCHOR, IMAGES_ANCHOR, MAP_COLORS, RELIEF_BOX, ZOOM } from './constants'

const { west, south, east, north } = RELIEF_BOX

const limitWidth = (pixels: number): ExpressionSpecification => ['interpolate', ['linear'], ['zoom'], 5, pixels / 2, 10, pixels]

// The ground of the map. What each module draws goes on it, below or above the borders.
export function createMapStyle(theme: Theme): StyleSpecification {
  const colors = MAP_COLORS[theme]
  return {
    version: 8,
    sources: {
      relief: {
        type: 'image', url: new URL('/map/relief.jpg', window.location.href).href,
        coordinates: [[west, north], [east, north], [east, south], [west, south]],
      },
      terrain:    { type: 'raster-dem', url: `${env.TILES_BASE}/relief`, tileSize: 256, encoding: 'terrarium' },
      volume:     { type: 'raster-dem', url: `${env.TILES_BASE}/relief`, tileSize: 256, encoding: 'terrarium' },
      boundaries: { type: 'vector', url: `${env.TILES_BASE}/boundaries` },
      outline:    { type: 'geojson', data: '/map/peru.json' },
    },
    layers: [
      { id: 'sea', type: 'background', paint: { 'background-color': colors.sea } },
      { id: 'relief', type: 'raster', source: 'relief', paint: { ...colors.relief, 'raster-fade-duration': 0 } },
      {
        id: 'hillshade', type: 'hillshade', source: 'terrain', minzoom: ZOOM.hillshade,
        paint: {
          'hillshade-exaggeration': ['interpolate', ['linear'], ['zoom'], ZOOM.hillshade, 0, ZOOM.hillshade + 1.5, 0.35],
          'hillshade-shadow-color': '#3A4C5E',
        },
      },
      { id: GROUND_ANCHOR, type: 'background', layout: { visibility: 'none' } },
      { id: IMAGES_ANCHOR, type: 'background', layout: { visibility: 'none' } },
      {
        id: 'departments', type: 'line', source: 'boundaries', 'source-layer': 'departments',
        paint: { 'line-color': colors.department, 'line-opacity': 0.85, 'line-width': limitWidth(2.2) },
      },
      {
        id: 'provinces', type: 'line', source: 'boundaries', 'source-layer': 'provinces', minzoom: ZOOM.provinces,
        paint: { 'line-color': colors.province, 'line-opacity': 0.65, 'line-width': limitWidth(1.4) },
      },
      {
        id: 'districts', type: 'line', source: 'boundaries', 'source-layer': 'districts', minzoom: ZOOM.districts,
        paint: { 'line-color': colors.province, 'line-opacity': 0.65, 'line-width': limitWidth(1), 'line-dasharray': [3, 2] },
      },
      { id: 'outline', type: 'line', source: 'outline', paint: { 'line-color': colors.outline, 'line-width': 1.5 } },
    ],
  }
}
