import { useMemo } from 'react'
import { MapThumbnail, useMapState } from '@/modules/map'
import { useCountryWeek } from '../api/use_country_week'
import { weekHexagons } from '../lib/hexagon_values'
import { createHexagonsPainter } from '../lib/hexagons_painter'

export default function WeekThumbnail() {
  const { start } = useMapState()
  const { data } = useCountryWeek(start)
  const paint = useMemo(() => data ? createHexagonsPainter(weekHexagons(data), 'rain_week') : null, [data])
  return <MapThumbnail paint={paint} />
}
