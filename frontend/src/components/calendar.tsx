import { useState } from 'react'
import { useTranslation } from 'react-i18next'
import { ChevronLeftIcon, ChevronRightIcon } from 'lucide-react'
import { useFormat } from '@/hooks/use_format'
import { DAYS_IN_WEEK } from '@/lib/constants'
import { addMonths, firstOfMonth, monthGrid } from '@/lib/days'
import CalendarDay from './calendar_day'
import IconButton from './icon_button'

// A month to pick a day from. `tinted` are the days that come with the picked one.
export default function Calendar({ value, tinted = [], first, last, isAvailable = () => true, onPick }: {
  value:        string
  tinted?:      string[]
  first:        string
  last:         string
  isAvailable?: (day: string) => boolean
  onPick:       (day: string) => void
}) {
  const { t } = useTranslation()
  const format = useFormat()
  const [month, setMonth] = useState(() => firstOfMonth(value))
  const grid = monthGrid(month)
  return (
    <div>
      <div className="flex items-center justify-between">
        <IconButton icon={ChevronLeftIcon} label={t('previous_month')} disabled={month <= firstOfMonth(first)} onClick={() => setMonth(addMonths(month, -1))} />
        <p aria-live="polite" className="text-ui-lead font-semibold">{format.month(month)}</p>
        <IconButton icon={ChevronRightIcon} label={t('next_month')} disabled={month >= firstOfMonth(last)} onClick={() => setMonth(addMonths(month, 1))} />
      </div>
      <div className="grid grid-cols-7 justify-items-center gap-y-0.5 pt-1">
        {grid.slice(0, DAYS_IN_WEEK).map(day => (
          <span key={day} aria-hidden className="py-1 text-ui-note text-muted-foreground">{format.weekday(day).slice(0, 2)}</span>
        ))}
        {grid.map(day => (
          <CalendarDay key={day} day={day} picked={day === value} tinted={tinted.includes(day)}
            disabled={day < first || day > last || !isAvailable(day)} onPick={onPick} />
        ))}
      </div>
    </div>
  )
}
