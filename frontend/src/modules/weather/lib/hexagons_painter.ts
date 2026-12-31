import { cellToBoundary } from 'h3-js'
import { projectLatitude, projectLongitude, type ThumbnailPainter } from '@/modules/map'
import type { Painted } from '../types/weather.types'
import type { HexagonValue } from './hexagon_values'
import { rampColor } from './ramp'

export function createHexagonsPainter(hexagons: HexagonValue[], painted: Painted): ThumbnailPainter {
  return (context, { toPixel }) => {
    for (const { cell, value } of hexagons) {
      const [red, green, blue, alpha] = rampColor(painted, value)
      context.beginPath()
      for (const [latitude, longitude] of cellToBoundary(cell)) {
        context.lineTo(...toPixel(projectLongitude(longitude), projectLatitude(latitude)))
      }
      context.fillStyle = `rgba(${red}, ${green}, ${blue}, ${alpha / 255})`
      context.fill()
    }
  }
}
