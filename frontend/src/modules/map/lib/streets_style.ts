import type { ExpressionSpecification, LayerSpecification } from 'maplibre-gl'
import type { Theme } from '@/stores/theme_store'
import { MAP_COLORS } from './constants'

const COLORS = {
  light: { land: '#F4F2EC', water: '#A9C6DB', green: '#DDE8D2', town: '#E9E5DC', building: '#DCD6CA', edge: '#C9A45E', main: '#FFD98C', road: '#FFFFFF', roadEdge: '#CFC9BC' },
  dark:  { land: '#17212E', water: '#0F2436', green: '#1B2C2A', town: '#1E2A39', building: '#263447', edge: '#5E4A22', main: '#A67F38', road: '#3A4A5E', roadEdge: '#111A25' },
} as const

const MAIN_ROADS = ['motorway', 'trunk', 'primary']
const SMALL_ROADS = ['secondary', 'tertiary', 'minor', 'service']
const NAMED_PLACES = ['town', 'village', 'suburb', 'neighbourhood']

type VectorLayer = Extract<LayerSpecification, { type: 'fill' | 'line' | 'symbol' }>

const classIn = (classes: string[]): ExpressionSpecification => ['in', ['get', 'class'], ['literal', classes]]
const width = (far: number, near: number): ExpressionSpecification => ['interpolate', ['exponential', 1.5], ['zoom'], 6, far, 17, near]

export const landColor = (theme: Theme) => COLORS[theme].land

export function streetLayers(theme: Theme): VectorLayer[] {
  const colors = COLORS[theme]
  const fill = (id: string, layer: string, color: string): VectorLayer =>
    ({ id: `streets_${id}`, type: 'fill', source: 'streets', 'source-layer': layer, paint: { 'fill-color': color } })
  const road = (id: string, classes: string[], minzoom: number, color: string, widths: ExpressionSpecification): VectorLayer => ({
    id: `streets_${id}`, type: 'line', source: 'streets', 'source-layer': 'transportation', minzoom, filter: classIn(classes),
    layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': color, 'line-width': widths },
  })
  return [
    { ...fill('green', 'landcover', colors.green), filter: classIn(['wood', 'grass']) } as VectorLayer,
    fill('town', 'landuse', colors.town),
    fill('water', 'water', colors.water),
    { id: 'streets_rivers', type: 'line', source: 'streets', 'source-layer': 'waterway', paint: { 'line-color': colors.water, 'line-width': width(0.6, 6) } },
    road('small_edge', SMALL_ROADS, 10, colors.roadEdge, width(0.6, 15)),
    road('main_edge', MAIN_ROADS, 5, colors.edge, width(1.4, 22)),
    road('small', SMALL_ROADS, 10, colors.road, width(0.3, 12)),
    road('main', MAIN_ROADS, 5, colors.main, width(0.7, 18)),
    { ...fill('buildings', 'building', colors.building), minzoom: 14 } as VectorLayer,
  ]
}

export function streetNames(theme: Theme): VectorLayer[] {
  const { text, halo } = MAP_COLORS[theme]
  const paint = { 'text-color': text, 'text-halo-color': halo, 'text-halo-width': 1.4 }
  return [
    {
      id: 'streets_road_names', type: 'symbol', source: 'streets', 'source-layer': 'transportation_name', minzoom: 12, paint,
      layout: { 'symbol-placement': 'line', 'text-field': ['get', 'name'], 'text-font': ['Inter'], 'text-size': 12 },
    },
    {
      id: 'streets_place_names', type: 'symbol', source: 'streets', 'source-layer': 'place', minzoom: 9, filter: classIn(NAMED_PLACES), paint,
      layout: { 'text-field': ['get', 'name'], 'text-font': ['Inter'], 'text-size': 12, 'text-padding': 6 },
    },
  ]
}
