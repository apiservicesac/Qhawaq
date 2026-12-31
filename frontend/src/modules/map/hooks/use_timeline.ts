import { DAYS_IN_VIEW } from '@/lib/constants'
import { daysFrom, today } from '@/lib/days'
import { useDays } from '../api/use_days'
import { FORECAST_LAYERS, WEATHER_DAYS_LAYER } from '../lib/constants'
import { stepsOf } from '../lib/timeline'
import type { TimelineStep } from '../types/map.types'
import { useMapState } from './use_map_state'

export function useTimeline() {
  const { layer, start, day, hour } = useMapState()
  const known = useDays().data
  const isForecast = FORECAST_LAYERS.some(forecast => forecast === layer)
  const isWeek = layer === 'rain_week'
  const layerDays = known?.get(isForecast ? WEATHER_DAYS_LAYER : layer)
  const days = daysFrom(start, DAYS_IN_VIEW)
  const isHourly = (candidate: string) => isForecast && !isWeek && candidate >= today()
  // The rest of today has its hours, though they do not make a whole day to sum up.
  const isRestOfToday = (candidate: string) => isForecast && !isWeek && candidate === today()
  const isAvailable = (candidate: string) => known === undefined || isRestOfToday(candidate) || (layerDays?.includes(candidate) ?? false)
  const now = new Date()
  const steps = days.filter(isAvailable).flatMap(candidate => stepsOf(candidate, isHourly(candidate), now))
  const first = steps.find(step => step.day === day) ?? { day, hour: null }
  const current: TimelineStep = steps.find(step => step.day === day && step.hour === hour) ?? first
  return { days, steps, current, isWeek, isAvailable, hasData: isWeek ? days.some(isAvailable) : isAvailable(day) }
}
