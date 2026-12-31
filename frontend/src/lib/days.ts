import { PERU_OFFSET, PERU_TIME_ZONE } from '@/lib/constants'

const DAY_PATTERN = /^\d{4}-\d{2}-\d{2}$/
const peruCalendar = new Intl.DateTimeFormat('en-CA', { timeZone: PERU_TIME_ZONE })

// A day is a `2026-12-31` string of Peru's calendar, as the API gives and takes it.
export function dayOf(moment: Date | string): string {
  return peruCalendar.format(new Date(moment))
}

export function today(): string {
  return dayOf(new Date())
}

export function isDay(text: string | null): text is string {
  return text !== null && DAY_PATTERN.test(text) && !Number.isNaN(Date.parse(text))
}

export function addDays(day: string, distance: number): string {
  const moved = new Date(`${day}T00:00:00Z`)
  moved.setUTCDate(moved.getUTCDate() + distance)
  return moved.toISOString().slice(0, 10)
}

export function daysFrom(start: string, count: number): string[] {
  return Array.from({ length: count }, (_, distance) => addDays(start, distance))
}

export function momentAt(day: string, hour: number): Date {
  return new Date(`${day}T${String(hour).padStart(2, '0')}:00:00${PERU_OFFSET}`)
}

export function firstOfMonth(day: string): string {
  return `${day.slice(0, 7)}-01`
}

export function addMonths(day: string, distance: number): string {
  const moved = new Date(`${firstOfMonth(day)}T00:00:00Z`)
  moved.setUTCMonth(moved.getUTCMonth() + distance)
  return moved.toISOString().slice(0, 10)
}

// Six weeks from the Monday on or before the first of the month.
export function monthGrid(day: string): string[] {
  const first = firstOfMonth(day)
  const sinceMonday = (new Date(`${first}T00:00:00Z`).getUTCDay() + 6) % 7
  return daysFrom(addDays(first, -sinceMonday), 42)
}
