import { useTranslation } from 'react-i18next'
import { useFormat } from '@/hooks/use_format'
import { dayOf } from '@/lib/days'
import { useForecastField } from '../api/use_forecast_field'
import { useWeatherView } from '../hooks/use_weather_view'

export default function WeatherSource() {
  const { t } = useTranslation('weather')
  const format = useFormat()
  const view = useWeatherView()
  const { data } = useForecastField(view?.shape === 'field' ? view.field : null)
  if (!view) return null
  if (!data) return <span>NOAA GFS</span>
  return <span>{t('run', { day: format.dayShort(dayOf(data.issued_at)), hour: format.hour(data.issued_at) })}</span>
}
