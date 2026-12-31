import type { CountryDay, CountryWeek, ForecastField } from '../types/weather.types'
import { kilometersPerHour } from './units'

export interface HexagonValue {
  cell:  string
  value: number
}

function pairs(cells: string[], values: (number | null)[]): HexagonValue[] {
  return cells.flatMap((cell, index) => {
    const value = values[index]
    return value === null ? [] : [{ cell, value }]
  })
}

export function dayHexagons(day: CountryDay, field: ForecastField): HexagonValue[] {
  if (field === 'temperature') return pairs(day.cells, day.maximum_temperature_celsius)
  if (field === 'precipitation') return pairs(day.cells, day.precipitation_millimeters)
  return pairs(day.cells, day.maximum_wind_meters_per_second.map(speed => speed === null ? null : kilometersPerHour(speed)))
}

export function weekHexagons(week: CountryWeek): HexagonValue[] {
  return pairs(week.cells, week.precipitation_millimeters)
}
