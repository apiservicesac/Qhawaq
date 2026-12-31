import { describe, expect, it } from 'vitest'
import { addDays, addMonths, dayOf, daysFrom, isDay, momentAt, monthGrid } from './days'

describe('days', () => {
  it('takes the day of Peru and not the one of London', () => {
    expect(dayOf('2026-12-31T02:00:00Z')).toBe('2026-12-30')
    expect(momentAt('2026-12-31', 1).toISOString()).toBe('2026-12-31T06:00:00.000Z')
  })

  it('crosses the end of a year', () => {
    expect(addDays('2026-12-31', 1)).toBe('2027-01-01')
    expect(addMonths('2027-01-31', -1)).toBe('2026-12-01')
    expect(daysFrom('2026-12-30', 3)).toEqual(['2026-12-30', '2026-12-31', '2027-01-01'])
  })

  it('starts the month on a Monday', () => {
    const grid = monthGrid('2026-12-15')
    expect(grid[0]).toBe('2026-11-30')
    expect(grid).toHaveLength(42)
  })

  it('refuses what is not a day', () => {
    expect(isDay('2026-13-40')).toBe(false)
    expect(isDay('ayer')).toBe(false)
    expect(isDay(null)).toBe(false)
    expect(isDay('2026-12-31')).toBe(true)
  })
})
