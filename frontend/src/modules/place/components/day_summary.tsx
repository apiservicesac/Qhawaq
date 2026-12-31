import { useTranslation } from 'react-i18next'
import { fullLevel } from '@/modules/hazards'
import type { daySummary } from '../lib/day_summary'

export default function DaySummary({ summary }: { summary: ReturnType<typeof daySummary> }) {
  const { t } = useTranslation(['place', 'hazards'])
  const { worst, earthquakes, bulletins, warnings } = summary
  const facts = [
    { name: t('worst_hazard'), value: worst ? `${t(`hazards:names.${worst.kind}`)}, ${fullLevel(worst.kind, worst.level).toLowerCase()}` : t('none') },
    { name: t('earthquakes_near'), value: earthquakes || t('none') },
    { name: t('bulletins_read'), value: bulletins || t('none') },
    { name: t('weather_warnings'), value: warnings || t('none') },
  ]
  return (
    <div className="px-5 pb-2.5 pt-4">
      <h2 className="pb-2 text-ui-lead">{t('day_summary')}</h2>
      <dl>
        {facts.map(({ name, value }) => (
          <div key={name} className="flex min-h-10.5 items-center justify-between gap-3 border-t border-rule py-1.5 text-ui-small">
            <dt className="text-subtle-foreground">{name}</dt>
            <dd className="text-right font-semibold">{value}</dd>
          </div>
        ))}
      </dl>
    </div>
  )
}
