import type { MapPoint } from '../types/map.types'

const TILE_PIXELS = 512

// Web Mercator, with the whole world from 0 to 1 on each axis.
export function projectLongitude(longitude: number): number {
  return (longitude + 180) / 360
}

export function projectLatitude(latitude: number): number {
  const sine = Math.sin((latitude * Math.PI) / 180)
  return 0.5 - Math.log((1 + sine) / (1 - sine)) / (4 * Math.PI)
}

export function latitudeAt(world: number): number {
  return (360 / Math.PI) * Math.atan(Math.exp((0.5 - world) * 2 * Math.PI)) - 90
}

export interface Projection {
  scale:   number
  toPixel: (worldX: number, worldY: number) => [number, number]
}

export function createProjection(width: number, height: number, center: MapPoint, zoom: number): Projection {
  const scale = TILE_PIXELS * 2 ** zoom
  const [centerX, centerY] = [projectLongitude(center.longitude), projectLatitude(center.latitude)]
  return {
    scale,
    toPixel: (worldX, worldY) => [width / 2 + (worldX - centerX) * scale, height / 2 + (worldY - centerY) * scale],
  }
}
