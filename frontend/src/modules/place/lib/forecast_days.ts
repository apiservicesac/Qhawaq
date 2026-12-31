import { dayOf } from '@/lib/days'
import type { ForecastStep } from '../types/place.types'
import { DAYS_AHEAD } from './constants'

export interface ForecastDay {
  day:         string
  highest:     number
  lowest:      number
  millimeters: number
}

export function forecastDays(steps: ForecastStep[], today: string): ForecastDay[] {
  const byDay = Map.groupBy(steps, step => dayOf(step.time))
  return [...byDay].filter(([day]) => day > today).slice(0, DAYS_AHEAD).map(([day, inDay]) => ({
    day,
    highest:     Math.max(...inDay.map(step => step.temperature_celsius)),
    lowest:      Math.min(...inDay.map(step => step.temperature_celsius)),
    millimeters: inDay.reduce((total, step) => total + step.precipitation_millimeters, 0),
  }))
}
