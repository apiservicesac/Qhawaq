import { useState } from 'react'
import { useTranslation } from 'react-i18next'
import { CalendarIcon } from 'lucide-react'
import Button from '@/components/button'
import Calendar from '@/components/calendar'
import FloatingPanel from '@/components/floating_panel'
import { useFormat } from '@/hooks/use_format'
import { DAYS_IN_VIEW } from '@/lib/constants'
import { daysFrom, today } from '@/lib/days'
import { useKnownDays } from '../hooks/use_known_days'
import { useMapState } from '../hooks/use_map_state'

export default function DayPicker() {
  const { t } = useTranslation('map')
  const format = useFormat()
  const { start, startOn } = useMapState()
  const { first, isKnown } = useKnownDays()
  const [open, setOpen] = useState(false)
  const close = () => setOpen(false)
  const now = today()
  const choose = (day: string) => {
    startOn(day)
    close()
  }
  return (
    <>
      <button type="button" aria-label={t('choose_day')} title={t('choose_day')} aria-haspopup="dialog" aria-expanded={open} onClick={() => setOpen(true)}
        className="grid size-13 shrink-0 place-items-center rounded-md bg-primary text-primary-foreground transition-colors hover:bg-primary-hover aria-expanded:bg-primary-hover">
        <CalendarIcon className="size-6" strokeWidth={1.8} aria-hidden />
      </button>
      {open && (
        <FloatingPanel label={t('choose_day')} onClose={close} className="shell:bottom-27 shell:left-4">
          <Calendar value={start} tinted={daysFrom(start, DAYS_IN_VIEW).slice(1)} first={first ?? now} last={now} isAvailable={isKnown} onPick={choose} />
          <p className="mb-3 mt-2 border-t border-rule px-1.5 pt-2.5 text-ui-meta text-muted-foreground">{t('days_shown', { count: DAYS_IN_VIEW })}</p>
          <Button variant="secondary" size="small" onClick={() => choose(now)} className="w-full">
            {t('back_to_today', { day: `${format.weekday(now)} ${format.dayShort(now)}` })}
          </Button>
        </FloatingPanel>
      )}
    </>
  )
}
