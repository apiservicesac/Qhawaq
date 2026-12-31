import { useTranslation } from 'react-i18next'
import Callout from '@/components/callout'
import { useFormat } from '@/hooks/use_format'
import { dayOf } from '@/lib/days'
import type { PlaceHazard } from '../types/place.types'

export default function LateSourceNotice({ hazards }: { hazards: PlaceHazard[] }) {
  const { t } = useTranslation('place')
  const format = useFormat()
  const late = hazards.map(({ source }) => source).filter(({ state }) => state === 'late' || state === 'failing')
  const readings = late.flatMap(source => source.last_success_at ?? []).sort()
  if (late.length === 0) return null
  return (
    <Callout title={t('late_source', { agency: late[0].agency })} className="mb-2.5">
      <p>{readings.length > 0 ? t('late_since', { day: format.dayShort(dayOf(readings[0])) }) : t('late_never')}</p>
    </Callout>
  )
}
