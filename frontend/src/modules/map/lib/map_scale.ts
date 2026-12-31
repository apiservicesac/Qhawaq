import { EQUATOR_METERS, SCALE_PIXELS, WORLD_PIXELS } from './constants'

export interface MapScale {
  meters: number
  pixels: number
}

export function metersPerPixel(latitude: number, zoom: number): number {
  return EQUATOR_METERS * Math.cos(latitude * Math.PI / 180) / (WORLD_PIXELS * 2 ** zoom)
}

// The longest round distance (1, 2 or 5 and zeros) that fits in the bar.
export function mapScale(metersInPixel: number): MapScale {
  const longest = metersInPixel * SCALE_PIXELS
  const power = 10 ** Math.floor(Math.log10(longest))
  const meters = [5, 2, 1].map(step => step * power).find(step => step <= longest) ?? power
  return { meters, pixels: meters / metersInPixel }
}
