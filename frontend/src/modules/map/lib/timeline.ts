import { momentAt } from '@/lib/days'
import type { TimelineStep } from '../types/map.types'
import { FORECAST_HOURS, HOURS_IN_DAY } from './constants'

const LONGEST_STEP_MS = 3 * 60 * 60 * 1000

export const hourSteps = (day: string): TimelineStep[] => FORECAST_HOURS.map(hour => ({ day, hour }))

// Hours that are already over are left out: a forecast says nothing of them.
export function stepsOf(day: string, hourly: boolean, now: Date): TimelineStep[] {
  if (!hourly) return [{ day, hour: null }]
  return hourSteps(day).filter(step => momentAt(day, step.hour ?? 0).getTime() > now.getTime() - LONGEST_STEP_MS)
}

// From 0, the start of the first day, to 1, the end of the last.
export function stepPosition(step: TimelineStep, days: string[]): number {
  const withinDay = step.hour === null ? 0.5 : step.hour / HOURS_IN_DAY
  return (days.indexOf(step.day) + withinDay) / days.length
}

export function nearestStep(position: number, steps: TimelineStep[], days: string[]): TimelineStep | null {
  const distance = (step: TimelineStep) => Math.abs(stepPosition(step, days) - position)
  return steps.reduce<TimelineStep | null>((best, step) => best && distance(best) <= distance(step) ? best : step, null)
}

export function sameStep(first: TimelineStep, second: TimelineStep): boolean {
  return first.day === second.day && first.hour === second.hour
}
