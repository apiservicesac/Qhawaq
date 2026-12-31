import { describe, expect, it } from 'vitest'
import type { PlaceHazard } from '../types/place.types'
import { hazardOutlook } from './hazard_outlook'

const hazard = (...levels: [string, number | null][]) => ({
  kind: 'river_flood', days: levels.map(([valid_on, level]) => ({ valid_on, level })),
}) as unknown as PlaceHazard

describe('hazardOutlook', () => {
  it('tells the level of today and when it gets worse', () => {
    expect(hazardOutlook(hazard(['2026-12-30', 2], ['2026-12-31', 2], ['2027-01-02', 3], ['2027-01-03', 3]), '2026-12-30'))
      .toEqual({ level: 2, rise: { day: '2027-01-02', level: 3 } })
  })

  it('does not call no data a level', () => {
    expect(hazardOutlook(hazard(['2026-12-29', 3]), '2026-12-30')).toEqual({ level: null, rise: null })
    expect(hazardOutlook(hazard(['2026-12-30', 0]), '2026-12-30')).toEqual({ level: 0, rise: null })
  })
})
