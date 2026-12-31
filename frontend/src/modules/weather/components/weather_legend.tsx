import { useTranslation } from 'react-i18next'
import { useIsFetching } from '@tanstack/react-query'
import { useFormat } from '@/hooks/use_format'
import { LegendCard } from '@/modules/map'
import { useWeatherView } from '../hooks/use_weather_view'
import { RAMPS } from '../lib/constants'
import { rampGradient } from '../lib/ramp'

export default function WeatherLegend() {
  const { t } = useTranslation('weather')
  const format = useFormat()
  const view = useWeatherView()
  const isLoading = useIsFetching({ queryKey: ['forecast_field'] }) > 0
  if (!view) return null
  const { labels, unit } = RAMPS[view.painted]
  const title = view.shape === 'day' ? t(`day_titles.${view.field}`) : t(`titles.${view.shape === 'week' ? 'rain_week' : view.field}`)
  return (
    <LegendCard title={title} className="shell:w-67.5">
      <div className="mb-1 h-3 rounded-xs" style={{ background: rampGradient(view.painted) }} />
      <div className="flex justify-between text-ui-note text-muted-foreground">
        {labels.map((label, index) => (
          <span key={label}>{index === 1 ? format.number(label) : `${format.number(label)} ${unit}`}</span>
        ))}
      </div>
      {view.shape === 'field' && isLoading && <p role="status" className="pt-1 text-ui-note text-muted-foreground">{t('loading')}</p>}
    </LegendCard>
  )
}
