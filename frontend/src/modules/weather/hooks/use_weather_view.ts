import { momentAt } from '@/lib/days'
import { useMapState, useTimeline } from '@/modules/map'
import type { WeatherView } from '../types/weather.types'

const FIELDS = ['temperature', 'precipitation', 'wind'] as const

export function useWeatherView(): WeatherView | null {
  const { layer, start } = useMapState()
  const { current, hasData } = useTimeline()
  if (!hasData) return null
  if (layer === 'rain_week') return { shape: 'week', painted: 'rain_week', day: start }
  const field = FIELDS.find(candidate => candidate === layer)
  if (!field) return null
  if (current.hour === null) return { shape: 'day', field, painted: field === 'precipitation' ? 'day_rain' : field, day: current.day }
  return { shape: 'field', field, painted: field, moment: momentAt(current.day, current.hour) }
}
