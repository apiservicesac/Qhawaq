import { describe, expect, it } from 'vitest'
import { createProjection, latitudeAt, projectLatitude, projectLongitude } from './projection'

describe('projection', () => {
  it('goes and comes back', () => {
    expect(latitudeAt(projectLatitude(-12.05))).toBeCloseTo(-12.05, 9)
    expect(projectLatitude(0)).toBeCloseTo(0.5, 12)
    expect(projectLongitude(-180)).toBe(0)
  })

  it('puts the center in the middle and the north above', () => {
    const center = { latitude: -9, longitude: -75 }
    const { toPixel } = createProjection(200, 100, center, 3)
    expect(toPixel(projectLongitude(-75), projectLatitude(-9))).toEqual([100, 50])
    expect(toPixel(projectLongitude(-75), projectLatitude(-5))[1]).toBeLessThan(50)
  })
})
