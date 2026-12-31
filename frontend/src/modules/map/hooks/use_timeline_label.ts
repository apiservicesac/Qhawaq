import { useTranslation } from 'react-i18next'
import { useFormat } from '@/hooks/use_format'
import { today } from '@/lib/days'
import { useTimeline } from './use_timeline'

export function useTimelineLabel(): string {
  const { t } = useTranslation('map')
  const format = useFormat()
  const { days, current, isWeek } = useTimeline()
  if (isWeek) return t('from_to', { start: format.dayShort(days[0]), end: format.dayShort(days[days.length - 1]) })
  const day = current.day === today() ? t('today', { day: format.dayLong(current.day) }) : format.dayLong(current.day)
  const withYear = current.day < today() ? format.dayWithYear(current.day) : day
  return current.hour === null ? withYear : t('at_hour', { day, hour: `${String(current.hour).padStart(2, '0')}:00` })
}
