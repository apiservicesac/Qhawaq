import { useState } from 'react'
import { useTranslation } from 'react-i18next'
import { CalendarIcon } from 'lucide-react'
import Calendar from '@/components/calendar'
import FloatingPanel from '@/components/floating_panel'
import { DAYS_IN_VIEW } from '@/lib/constants'
import { addDays, daysFrom, today } from '@/lib/days'
import { HISTORY_DAYS } from '../lib/constants'

export default function HistoryDayPicker({ end, onPick }: { end: string; onPick: (day: string) => void }) {
  const { t } = useTranslation('place')
  const [open, setOpen] = useState(false)
  const close = () => setOpen(false)
  const now = today()
  return (
    <div className="relative">
      <button type="button" aria-label={t('choose_last_day')} title={t('choose_last_day')} aria-haspopup="dialog" aria-expanded={open} onClick={() => setOpen(true)}
        className="grid size-icon-button place-items-center rounded-md bg-primary text-primary-foreground transition-colors hover:bg-primary-hover aria-expanded:bg-primary-hover shell:size-13">
        <CalendarIcon className="size-6" strokeWidth={1.8} aria-hidden />
      </button>
      {open && (
        <FloatingPanel label={t('choose_last_day')} onClose={close} className="shell:left-0 shell:top-full shell:mt-2">
          <Calendar value={end} tinted={daysFrom(addDays(end, 1 - DAYS_IN_VIEW), DAYS_IN_VIEW - 1)} first={addDays(now, -HISTORY_DAYS)} last={now}
            onPick={day => { onPick(day); close() }} />
          <p className="mt-2 border-t border-rule px-1.5 pt-2.5 text-ui-meta text-muted-foreground">{t('days_shown', { count: DAYS_IN_VIEW })}</p>
        </FloatingPanel>
      )}
    </div>
  )
}
