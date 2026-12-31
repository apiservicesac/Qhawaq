import { useTranslation } from 'react-i18next'
import { useFormat } from '@/hooks/use_format'
import { kilometersPerHour } from '@/modules/weather'
import type { ForecastStep } from '../types/place.types'
import WeatherFigure from './weather_figure'

export default function CurrentWeather({ step }: { step: ForecastStep }) {
  const { t } = useTranslation('place')
  const format = useFormat()
  return (
    <div className="grid grid-cols-3 pb-3 pt-2.5">
      <WeatherFigure value={format.number(step.temperature_celsius)} unit="°C" label={t('temperature')} />
      <WeatherFigure value={format.number(step.precipitation_millimeters, 1)} unit="mm" label={t('rain_in_three_hours')} />
      <WeatherFigure value={format.number(kilometersPerHour(step.wind_meters_per_second))} unit="km/h" label={t('wind')} />
    </div>
  )
}
