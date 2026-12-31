import { lazy, Suspense } from 'react'
import { useWeatherView } from '../hooks/use_weather_view'
import FieldImage from './field_image'

// deck.gl is heavy: it comes only when people ask for wind or hexagons.
const WindLines = lazy(() => import('./wind_lines'))
const DayHexagons = lazy(() => import('./day_hexagons'))
const WeekHexagons = lazy(() => import('./week_hexagons'))

export default function WeatherLayers() {
  const view = useWeatherView()
  if (!view) return null
  return (
    <>
      {/* Outside Suspense: waiting for the wind would mount it twice, and the map would keep the canvas of the first. */}
      {view.shape === 'field' && <FieldImage field={view.field} painted={view.painted} moment={view.moment} />}
      <Suspense>
        {view.shape === 'week' && <WeekHexagons day={view.day} />}
        {view.shape === 'day' && <DayHexagons day={view.day} field={view.field} painted={view.painted} />}
        {view.shape === 'field' && view.field !== 'precipitation' && <WindLines moment={view.moment} />}
      </Suspense>
    </>
  )
}
