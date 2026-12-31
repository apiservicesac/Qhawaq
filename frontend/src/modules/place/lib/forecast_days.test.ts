import { expect, it } from 'vitest'
import { forecastDays } from './forecast_days'

const step = (time: string, celsius: number, millimeters: number) => ({
  time, temperature_celsius: celsius, precipitation_millimeters: millimeters, wind_meters_per_second: 1, wind_from_degrees: 0,
})

it('sums up each day after today, by the clock of Peru', () => {
  const steps = [step('2026-12-31T04:00:00Z', 30, 9), step('2026-12-31T06:00:00Z', 20, 1), step('2027-01-01T03:00:00Z', 26, 2.5)]
  expect(forecastDays(steps, '2026-12-30')).toEqual([{ day: '2026-12-31', highest: 26, lowest: 20, millimeters: 3.5 }])
})
