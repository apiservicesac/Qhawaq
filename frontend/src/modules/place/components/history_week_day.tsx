import { useTranslation } from 'react-i18next'
import { useFormat } from '@/hooks/use_format'
import { cn } from '@/lib/utils'
import type { PlaceDay } from '../types/place.types'

export default function HistoryWeekDay({ day: { day, events }, isChosen, onChoose }: { day: PlaceDay; isChosen: boolean; onChoose: () => void }) {
  const { t } = useTranslation('place')
  const format = useFormat()
  const count = events.length
  return (
    <button type="button" aria-pressed={isChosen} aria-label={t('day_with_events', { day: format.dayLong(day), count })} onClick={onChoose}
      className="group relative grid min-w-0 grid-rows-[20px_38px] items-center justify-items-center gap-1.5 rounded-md pb-2 pt-1 shell:grid-rows-[24px_38px]">
      <span className="whitespace-nowrap text-ui-note font-medium text-subtle-foreground group-aria-pressed:font-semibold group-aria-pressed:text-primary shell:text-ui-small">
        {format.weekday(day)} {format.dayNumber(day)}
      </span>
      <span className={cn('grid place-items-center rounded-full font-semibold text-ui-small ring-5 ring-card group-hover:outline-2 group-hover:outline-offset-5 group-hover:outline-input group-aria-pressed:bg-primary group-aria-pressed:text-primary-foreground group-aria-pressed:outline-2 group-aria-pressed:outline-offset-5 group-aria-pressed:outline-primary',
        count > 0 ? 'size-9 bg-selected text-selected-foreground' : 'size-3 border-2 border-input bg-card')}>
        {count > 0 && count}
      </span>
    </button>
  )
}
