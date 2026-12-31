import type { Position } from 'geojson'
import { CORNER_DECIMALS } from './constants'

// As the API takes a polygon: longitude,latitude;longitude,latitude
export function polygonText(corners: Position[]): string {
  return corners.map(corner => corner.slice(0, 2).map(degrees => degrees.toFixed(CORNER_DECIMALS)).join(',')).join(';')
}
