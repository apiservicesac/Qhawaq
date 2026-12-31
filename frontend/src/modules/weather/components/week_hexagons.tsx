import { useMemo } from 'react'
import { useCountryWeek } from '../api/use_country_week'
import { weekHexagons } from '../lib/hexagon_values'
import Hexagons from './hexagons'

export default function WeekHexagons({ day }: { day: string }) {
  const { data } = useCountryWeek(day)
  const hexagons = useMemo(() => data ? weekHexagons(data) : [], [data])
  return <Hexagons hexagons={hexagons} painted="rain_week" />
}
