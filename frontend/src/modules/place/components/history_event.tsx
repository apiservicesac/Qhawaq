import { useTranslation } from 'react-i18next'
import IconTile from '@/components/icon_tile'
import { useFormat } from '@/hooks/use_format'
import { useEventTexts } from '../hooks/use_event_texts'
import { EVENT_ICONS } from '../lib/event_icons'
import type { PlaceEvent } from '../types/place.types'
import EventBadge from './event_badge'

export default function HistoryEvent({ event }: { event: PlaceEvent }) {
  const { t } = useTranslation('place')
  const format = useFormat()
  const { title, details, note } = useEventTexts(event)
  return (
    <li className="group relative grid grid-cols-[52px_40px_minmax(0,1fr)] gap-x-3.5">
      <span className="pt-5.25 text-right text-ui-small font-semibold">{event.at && <time dateTime={event.at}>{format.hour(event.at)}</time>}</span>
      <span className="relative flex justify-center pt-3.5 before:absolute before:inset-y-0 before:left-4.75 before:w-0.5 before:bg-border group-first:before:top-8.5 group-last:before:bottom-auto group-last:before:h-8.5 group-only:before:hidden">
        <IconTile icon={EVENT_ICONS[event.kind]} className="relative ring-4 ring-card" />
      </span>
      <div className="min-w-0 border-b border-rule pb-4 pt-4 group-last:border-b-0">
        <h3 className="flex flex-wrap items-center gap-x-2.5 gap-y-1 font-semibold">{title}<EventBadge event={event} /></h3>
        {details.map(detail => <p key={detail} className="mt-0.75 text-ui-small text-subtle-foreground">{detail}</p>)}
        <p className="mt-1 text-ui-meta text-muted-foreground">
          {note} <a href={event.url} target="_blank" rel="noreferrer" className="whitespace-nowrap text-primary underline">{t('see_original')}</a>
        </p>
      </div>
    </li>
  )
}
