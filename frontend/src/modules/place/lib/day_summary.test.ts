import { describe, expect, it } from 'vitest'
import type { PlaceDay, PlaceEvent } from '../types/place.types'
import { daySummary } from './day_summary'

const highest = { gully: 4, river_flood: 3, wildfire: 5, weather: 4 }
const event = (kind: PlaceEvent['kind'], level: number | null = null) => ({ kind, level }) as PlaceEvent
const day = (...events: PlaceEvent[]): PlaceDay => ({ day: '2026-12-30', bulletins: ['gully', 'river_flood'], weather: null, events })

describe('daySummary', () => {
  it('finds the worst hazard in its own scale', () => {
    const summary = daySummary(day(event('gully', 3), event('river_flood', 3), event('earthquake')), highest)
    expect(summary.worst?.kind).toBe('river_flood')
    expect(summary).toMatchObject({ earthquakes: 1, warnings: 0, bulletins: 2 })
  })

  it('does not take a low wildfire index for a hazard', () => {
    expect(daySummary(day(event('wildfire', 1)), highest).worst).toBeNull()
  })
})
