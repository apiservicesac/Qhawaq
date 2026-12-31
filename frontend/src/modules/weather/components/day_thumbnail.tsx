import { useMemo } from 'react'
import { MapThumbnail, useDays, useMapState, WEATHER_DAYS_LAYER } from '@/modules/map'
import { useCountryDay } from '../api/use_country_day'
import { dayHexagons } from '../lib/hexagon_values'
import { createHexagonsPainter } from '../lib/hexagons_painter'
import type { ForecastField, Painted } from '../types/weather.types'

export default function DayThumbnail({ field, painted }: { field: ForecastField; painted: Painted }) {
  const { start } = useMapState()
  const firstDay = useDays().data?.get(WEATHER_DAYS_LAYER)?.find(day => day >= start)
  const { data } = useCountryDay(firstDay ?? null)
  const paint = useMemo(() => data ? createHexagonsPainter(dayHexagons(data, field), painted) : null, [data, field, painted])
  return <MapThumbnail paint={paint} />
}
