import { traceRings, type ThumbnailPainter } from '@/modules/map'
import type { HazardArea, LegendClass } from '../types/hazards.types'
import { levelColor } from './level_color'

export function createAreasPainter(areas: HazardArea[], legend: LegendClass[]): ThumbnailPainter {
  return (context, projection) => {
    for (const { level, rings } of areas) {
      traceRings(context, projection, rings)
      context.fillStyle = levelColor(legend, level)
      context.fill('evenodd')
    }
  }
}
