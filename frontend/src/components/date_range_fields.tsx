import { useTranslation } from 'react-i18next'
import { today } from '@/lib/days'
import type { DateRange } from '@/lib/date_range'
import DateField from './date_field'

export default function DateRangeFields({ value, onChange }: { value: DateRange; onChange: (range: DateRange) => void }) {
  const { t } = useTranslation()
  const now = today()
  return (
    <div className="grid grid-cols-2 gap-2.5">
      <DateField label={t('from')} value={value.start} last={now} onChange={start => onChange({ start, end: start > value.end ? start : value.end })} />
      <DateField label={t('to')} value={value.end} last={now} onChange={end => onChange({ start: end < value.start ? end : value.start, end })} />
    </div>
  )
}
