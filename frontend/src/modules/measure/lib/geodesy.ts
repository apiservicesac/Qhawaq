import type { Position } from 'geojson'
import { EARTH_RADIUS_METERS } from './constants'

const radians = (degrees: number) => degrees * Math.PI / 180

export function distanceBetween([west, south]: Position, [east, north]: Position): number {
  const acrossLatitude = Math.sin(radians(north - south) / 2) ** 2
  const acrossLongitude = Math.sin(radians(east - west) / 2) ** 2
  const chord = acrossLatitude + Math.cos(radians(south)) * Math.cos(radians(north)) * acrossLongitude
  return 2 * EARTH_RADIUS_METERS * Math.asin(Math.sqrt(chord))
}

export function lengthOf(line: Position[]): number {
  return line.slice(1).reduce((total, point, index) => total + distanceBetween(line[index], point), 0)
}

export const closed = (corners: Position[]): Position[] => [...corners, corners[0]]

export function areaOf(corners: Position[]): number {
  const twice = corners.reduce((total, [longitude, latitude], index) => {
    const [nextLongitude, nextLatitude] = corners[(index + 1) % corners.length]
    return total + radians(nextLongitude - longitude) * (2 + Math.sin(radians(latitude)) + Math.sin(radians(nextLatitude)))
  }, 0)
  return Math.abs(twice) * EARTH_RADIUS_METERS ** 2 / 2
}
