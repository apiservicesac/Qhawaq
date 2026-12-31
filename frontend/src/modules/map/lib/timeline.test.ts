import { describe, expect, it } from 'vitest'
import { nearestStep, stepPosition, stepsOf } from './timeline'

const days = ['2026-12-30', '2026-12-31']
const evening = new Date('2026-12-31T02:30:00Z')

describe('timeline', () => {
  it('leaves out the hours of today that are over', () => {
    expect(stepsOf('2026-12-30', true, evening).map(step => step.hour)).toEqual([19, 22])
    expect(stepsOf('2026-12-31', true, evening)).toHaveLength(8)
    expect(stepsOf('2026-12-30', false, evening)).toEqual([{ day: '2026-12-30', hour: null }])
  })

  it('puts a day in its middle and an hour in its place', () => {
    expect(stepPosition({ day: '2026-12-30', hour: null }, days)).toBe(0.25)
    expect(stepPosition({ day: '2026-12-31', hour: 12 }, days)).toBe(0.75)
  })

  it('goes to the nearest step there is', () => {
    const steps = days.flatMap(day => stepsOf(day, true, evening))
    expect(nearestStep(0, steps, days)).toEqual({ day: '2026-12-30', hour: 19 })
    expect(nearestStep(1, steps, days)).toEqual({ day: '2026-12-31', hour: 22 })
    expect(nearestStep(0.5, [], days)).toBeNull()
  })
})
