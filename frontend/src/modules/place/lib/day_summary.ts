import type { HazardKind } from '@/modules/hazards'
import type { PlaceDay, PlaceEvent } from '../types/place.types'

const HAZARDS: readonly string[] = ['gully', 'river_flood', 'wildfire', 'weather'] satisfies HazardKind[]
// The lowest wildfire index means there is no hazard.
const CALM_WILDFIRE = 1

export type HazardEvent = PlaceEvent & { kind: HazardKind; level: number }

const isHazard = (event: PlaceEvent): event is HazardEvent => HAZARDS.includes(event.kind) && event.level !== null

// Hazards count their levels differently, so they are compared by how far up their own scale they are.
export function daySummary({ events, bulletins }: PlaceDay, highestLevel: Record<HazardKind, number>) {
  const hazards = events.filter(isHazard).filter(({ kind, level }) => level > (kind === 'wildfire' ? CALM_WILDFIRE : 0))
  const severity = ({ kind, level }: HazardEvent) => level / highestLevel[kind]
  return {
    worst:       hazards.sort((first, second) => severity(second) - severity(first))[0] ?? null,
    earthquakes: events.filter(({ kind }) => kind === 'earthquake').length,
    warnings:    events.filter(({ kind }) => kind === 'weather').length,
    bulletins:   bulletins.length,
  }
}
