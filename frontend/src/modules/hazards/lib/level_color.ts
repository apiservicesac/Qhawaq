import type { ExpressionSpecification } from 'maplibre-gl'
import type { LegendClass } from '../types/hazards.types'

const TRANSPARENT = 'rgba(0, 0, 0, 0)'

export function cssColor({ color, opacity }: LegendClass): string {
  return `${color}${Math.round(opacity * 255).toString(16).padStart(2, '0')}`
}

export function levelColor(legend: LegendClass[], level: number): string {
  const found = legend.find(({ minimum }) => minimum === level)
  return found ? cssColor(found) : TRANSPARENT
}

export function levelPaint(legend: LegendClass[]): ExpressionSpecification {
  const steps = legend.flatMap(entry => [entry.minimum ?? 0, cssColor(entry)])
  return ['step', ['get', 'level'], TRANSPARENT, ...steps] as unknown as ExpressionSpecification
}
