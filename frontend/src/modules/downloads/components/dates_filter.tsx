import { useTranslation } from 'react-i18next'
import { CalendarIcon } from 'lucide-react'
import DateRangeFields from '@/components/date_range_fields'
import { useFormat } from '@/hooks/use_format'
import type { DateRange } from '@/lib/date_range'
import FilterButton from './filter_button'

export default function DatesFilter({ value, onChange }: { value: DateRange; onChange: (range: DateRange) => void }) {
  const { t } = useTranslation('downloads')
  const format = useFormat()
  const text = value.start === value.end
    ? format.dayShort(value.start)
    : t('from_to', { start: format.dayShort(value.start), end: format.dayShort(value.end) })
  return <FilterButton label={t('dates')} value={text} icon={CalendarIcon}>{() => <DateRangeFields value={value} onChange={onChange} />}</FilterButton>
}
