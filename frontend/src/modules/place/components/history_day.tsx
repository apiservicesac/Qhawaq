import { useState } from 'react'
import { useTranslation } from 'react-i18next'
import { CalendarCheckIcon } from 'lucide-react'
import EmptyState from '@/components/empty_state'
import SegmentedControl from '@/components/segmented_control'
import { useFormat } from '@/hooks/use_format'
import { EVENT_FILTERS } from '../lib/constants'
import type { EventFilter, PlaceDay } from '../types/place.types'
import HistoryEvent from './history_event'

const FILTERS: EventFilter[] = ['all', 'hazards', 'earthquakes', 'weather']

export default function HistoryDay({ day }: { day: PlaceDay }) {
  const { t } = useTranslation('place')
  const format = useFormat()
  const [filter, setFilter] = useState<EventFilter>('all')
  const events = day.events.filter(({ kind }) => EVENT_FILTERS[filter].includes(kind))
  const hint = day.bulletins.length > 0 ? t('nothing_read', { count: day.bulletins.length }) : t('nothing_kept')
  return (
    <section className="min-w-0 border-border bg-card max-shell:border-t shell:rounded-lg shell:border">
      <div className="flex items-center justify-between gap-4 border-rule px-4 pt-3.5 max-wide:flex-wrap shell:border-b shell:px-6 shell:py-4">
        <h2 className="text-ui-heading">{format.dayTitle(day.day)}</h2>
        <SegmentedControl label={t('what_to_show')} value={filter} onChange={setFilter} className="max-shell:hidden shell:w-107.5"
          options={FILTERS.map(value => ({ value, label: t(`filters.${value}`) }))} />
      </div>
      {events.length > 0
        ? <ol className="pb-4 pl-1 pr-4 shell:px-6 shell:pb-5 shell:pt-1">{events.map((event, index) => <HistoryEvent key={index} event={event} />)}</ol>
        : <EmptyState icon={CalendarCheckIcon} title={t('nothing')} description={filter === 'all' ? hint : undefined} />}
    </section>
  )
}
