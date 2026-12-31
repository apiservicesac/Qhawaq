import { useEffect, useRef, type KeyboardEvent, type PointerEvent } from 'react'
import { useTranslation } from 'react-i18next'
import { useFormat } from '@/hooks/use_format'
import { cn } from '@/lib/utils'
import { useMapState } from '../hooks/use_map_state'
import { useTimeline } from '../hooks/use_timeline'
import { nearestStep, sameStep, stepPosition } from '../lib/timeline'
import type { TimelineStep } from '../types/map.types'

export default function TimelineTrack({ label }: { label: string }) {
  const { t } = useTranslation('map')
  const format = useFormat()
  const { goTo } = useMapState()
  const { days, steps, current, isWeek, isAvailable } = useTimeline()

  // The step asked for while the map is still drawing: the next key goes on from it.
  const asked = useRef<TimelineStep>(null)
  useEffect(() => {
    if (asked.current && sameStep(asked.current, current)) asked.current = null
  }, [current])

  const goNear = (event: PointerEvent<HTMLDivElement>) => {
    const { left, width } = event.currentTarget.getBoundingClientRect()
    const step = nearestStep((event.clientX - left) / width, steps, days)
    if (!step || sameStep(step, current)) return
    asked.current = step
    goTo(step)
  }
  const goBeside = (event: KeyboardEvent) => {
    const distance = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1 }[event.key]
    if (!distance) return
    event.preventDefault()
    const from = asked.current ?? current
    const next = steps[steps.findIndex(step => sameStep(step, from)) + distance]
    if (!next) return
    asked.current = next
    goTo(next)
  }

  return (
    <div role="slider" tabIndex={isWeek ? -1 : 0} aria-label={t('day')} aria-disabled={isWeek || undefined}
      aria-valuemin={0} aria-valuemax={steps.length - 1} aria-valuenow={steps.findIndex(step => sameStep(step, current))} aria-valuetext={label}
      onKeyDown={goBeside}
      onPointerDown={event => { if (!isWeek) { event.currentTarget.setPointerCapture(event.pointerId); goNear(event) } }}
      onPointerMove={event => { if (event.buttons > 0 && !isWeek) goNear(event) }}
      className={cn('relative grid touch-none select-none grid-cols-7 border-t-4 rounded-xs', isWeek ? 'border-primary' : 'cursor-pointer border-selected')}>
      {days.map(day => (
        <span key={day} title={isAvailable(day) ? undefined : t('no_data')}
          className={cn('whitespace-nowrap border-l border-border pl-2 pt-3 text-ui-note text-muted-foreground', !isAvailable(day) && 'text-input')}>
          <span className="hidden @min-[760px]:inline">{format.weekday(day)} </span>{format.dayNumber(day)}
        </span>
      ))}
      {!isWeek && (
        <span className="absolute -top-3.25 size-5.5 -translate-x-1/2 rounded-full border-4 border-card bg-primary outline-[1.5px] outline-primary"
          style={{ left: `${stepPosition(current, days) * 100}%` }} />
      )}
    </div>
  )
}
