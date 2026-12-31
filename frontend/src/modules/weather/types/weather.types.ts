import type { Api } from '@/lib/api.schemas'

export type ForecastField = Api<'ForecastField'>
export type FieldData = Api<'ForecastFieldResponse'>
export type CountryDay = Api<'CountryDayResponse'>
export type CountryWeek = Api<'CountryWeekResponse'>
export type Color = [red: number, green: number, blue: number, alpha: number]
export type Painted = 'temperature' | 'precipitation' | 'day_rain' | 'wind' | 'rain_week'

// What the map shows of the weather: a field for an hour, or a value for each hexagon of a day.
export type WeatherView =
  | { shape: 'field'; field: ForecastField; painted: Painted; moment: Date }
  | { shape: 'day'; field: ForecastField; painted: Painted; day: string }
  | { shape: 'week'; painted: Painted; day: string }
