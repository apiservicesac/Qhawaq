import { useTranslation } from 'react-i18next'
import { today } from '@/lib/days'
import { forecastDays } from '../lib/forecast_days'
import type { ForecastStep } from '../types/place.types'
import NextDay from './next_day'

export default function NextDays({ steps }: { steps: ForecastStep[] }) {
  const { t } = useTranslation('place')
  const days = forecastDays(steps, today())
  const wettest = Math.max(1, ...days.map(({ millimeters }) => millimeters))
  return (
    <section className="border-t border-rule pt-2.5">
      <h3 className="text-ui-small font-semibold">{t('next_days')}</h3>
      <ul className="grid auto-cols-fr grid-flow-col pb-0.5 pt-1">
        {days.map(day => <NextDay key={day.day} forecast={day} wettest={wettest} />)}
      </ul>
      <p className="pb-4 text-ui-meta text-muted-foreground">{t('next_days_note')}</p>
    </section>
  )
}
