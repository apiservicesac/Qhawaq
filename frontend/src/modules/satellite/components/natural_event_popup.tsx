import { useTranslation } from 'react-i18next'
import { useFormat } from '@/hooks/use_format'
import type { Api } from '@/lib/api.schemas'
import { dayOf } from '@/lib/days'
import { MapPopup } from '@/modules/map'
import { categoryName } from '../lib/category_name'

export default function NaturalEventPopup({ event, onClose }: { event: Api<'NaturalEventResponse'>; onClose: () => void }) {
  const { t } = useTranslation('satellite')
  const format = useFormat()
  const started = format.dayShort(dayOf(event.started_at))
  return (
    <MapPopup point={event} title={categoryName(event.category)} onClose={onClose}>
      <p>{event.title}</p>
      <p>{event.closed_at ? t('from_to', { started, closed: format.dayShort(dayOf(event.closed_at)) }) : t('since', { started })}</p>
      <a href={event.url} target="_blank" rel="noreferrer" className="font-semibold text-primary hover:underline">{t('see_original')}</a>
    </MapPopup>
  )
}
