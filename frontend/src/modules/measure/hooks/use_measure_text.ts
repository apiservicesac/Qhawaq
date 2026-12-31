import { useTranslation } from 'react-i18next'
import { useFormat } from '@/hooks/use_format'
import { FEWEST_POINTS, SQUARE_KILOMETER } from '../lib/constants'
import { areaOf, closed, distanceBetween, lengthOf } from '../lib/geodesy'
import { useMeasureStore } from '../stores/measure_store'

// The number, and the line below it that says what comes next or adds a detail.
export function useMeasureText(): { value: string; hint: string } {
  const { t } = useTranslation('measure')
  const format = useFormat()
  const { points, mode } = useMeasureStore()
  const missing = FEWEST_POINTS[mode] - points.length
  const isArea = mode === 'area'
  const squareKilometers = isArea && missing <= 0 ? areaOf(points) / SQUARE_KILOMETER : 0
  const value = isArea ? `${format.number(squareKilometers, squareKilometers > 0 && squareKilometers < 100 ? 2 : 0)} km²` : format.distance(lengthOf(points))
  if (points.length === 0) return { value, hint: t('first_point') }
  if (missing > 0) return { value, hint: t('missing', { count: missing }) }
  if (isArea) return { value, hint: t('perimeter', { distance: format.distance(lengthOf(closed(points))) }) }
  const [before, last] = points.slice(-2)
  return { value, hint: t('last_part', { count: points.length - 1, distance: format.distance(distanceBetween(before, last)) }) }
}
