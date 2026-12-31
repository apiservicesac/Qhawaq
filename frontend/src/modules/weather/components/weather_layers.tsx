import { useWeatherView } from '../hooks/use_weather_view'
import DayHexagons from './day_hexagons'
import FieldImage from './field_image'
import WeekHexagons from './week_hexagons'
import WindLines from './wind_lines'

export default function WeatherLayers() {
  const view = useWeatherView()
  if (!view) return null
  return (
    <>
      {view.shape === 'field' && <FieldImage field={view.field} painted={view.painted} moment={view.moment} />}
      {view.shape === 'week' && <WeekHexagons day={view.day} />}
      {view.shape === 'day' && <DayHexagons day={view.day} field={view.field} painted={view.painted} />}
      {view.shape === 'field' && view.field !== 'precipitation' && <WindLines moment={view.moment} />}
    </>
  )
}
