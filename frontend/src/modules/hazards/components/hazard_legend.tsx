import { useTranslation } from 'react-i18next'
import { useFormat } from '@/hooks/use_format'
import { today } from '@/lib/days'
import { cn } from '@/lib/utils'
import { LegendCard, useTimeline } from '@/modules/map'
import { useLegend } from '../hooks/use_legend'
import { useSelectedKind } from '../hooks/use_selected_kind'
import { cssColor } from '../lib/level_color'
import { shortLevel } from '../lib/level_name'

export default function HazardLegend() {
  const { t } = useTranslation('hazards')
  const format = useFormat()
  const { current, hasData } = useTimeline()
  const kind = useSelectedKind()
  const legend = useLegend(kind ?? 'gully')
  if (!kind) return null
  const hazard = t(`names.${kind}`)
  const title = current.day === today() ? t('level_today', { hazard }) : t('level_on', { hazard, day: format.dayShort(current.day) })
  return (
    <LegendCard title={title} className={cn(kind === 'wildfire' && 'shell:w-96')}>
      {hasData
        ? (
          <ul className="grid auto-cols-fr grid-flow-col gap-1">
            {legend.map((entry, index) => (
              <li key={entry.label} className="text-ui-note text-muted-foreground">
                <span className="mb-1 block h-2 rounded-xs border border-black/15" style={{ background: cssColor(entry) }} />
                {shortLevel(kind, index + 1)}
              </li>
            ))}
          </ul>
        )
        : <p className="text-ui-note text-muted-foreground">{t('no_bulletin')}</p>}
    </LegendCard>
  )
}
