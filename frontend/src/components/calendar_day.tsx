import { useFormat } from '@/hooks/use_format'
import { cn } from '@/lib/utils'

export default function CalendarDay({ day, picked, tinted, disabled, onPick }: {
  day: string; picked: boolean; tinted: boolean; disabled: boolean; onPick: (day: string) => void
}) {
  const format = useFormat()
  return (
    <button type="button" aria-label={format.dayWithYear(day)} aria-pressed={picked} disabled={disabled} onClick={() => onPick(day)}
      className={cn('size-10.5 rounded-md text-ui-small font-medium transition-colors enabled:hover:bg-accent disabled:font-normal disabled:text-input',
        tinted && 'bg-selected text-selected-foreground',
        picked && 'bg-primary font-semibold text-primary-foreground enabled:hover:bg-primary disabled:text-primary-foreground')}>
      {format.dayNumber(day)}
    </button>
  )
}
