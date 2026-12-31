import { useMemo } from 'react'
import { useCountryDay } from '../api/use_country_day'
import { dayHexagons } from '../lib/hexagon_values'
import type { ForecastField, Painted } from '../types/weather.types'
import Hexagons from './hexagons'

export default function DayHexagons({ day, field, painted }: { day: string; field: ForecastField; painted: Painted }) {
  const { data } = useCountryDay(day)
  const hexagons = useMemo(() => data ? dayHexagons(data, field) : [], [data, field])
  return <Hexagons hexagons={hexagons} painted={painted} />
}
