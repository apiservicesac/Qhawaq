import { describe, expect, it } from 'vitest'
import { createSampler, nearestTime } from './field_grid'

const sample = createSampler({ north: 0, west: -80, step_degrees: 1, rows: 2, columns: 2 })

describe('createSampler', () => {
  it('reads between the four points around', () => {
    expect(sample([0, 10, 20, 30], 0, -80)).toBe(0)
    expect(sample([0, 10, 20, 30], -1, -79)).toBe(30)
    expect(sample([0, 10, 20, 30], -0.5, -79.5)).toBe(15)
  })

  it('has nothing to say outside', () => {
    expect(sample([0, 10, 20, 30], 1, -80)).toBeNull()
    expect(sample([0, 10, 20, 30], 0, -78)).toBeNull()
  })
})

it('finds the nearest time', () => {
  expect(nearestTime(['2026-12-31T00:00:00Z', '2026-12-31T03:00:00Z'], new Date('2026-12-31T02:00:00Z'))).toBe(1)
})
