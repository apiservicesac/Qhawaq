import type { PlaceHazard } from '../types/place.types'

export interface HazardOutlook {
  level: number | null
  // The first day that gets worse than today.
  rise:  { day: string; level: number } | null
}

export function hazardOutlook({ days }: PlaceHazard, today: string): HazardOutlook {
  const level = days.find(day => day.valid_on === today)?.level ?? null
  const worse = days.filter(day => day.valid_on > today && (day.level ?? 0) > (level ?? 0))
  const highest = Math.max(0, ...worse.map(day => day.level ?? 0))
  const first = worse.find(day => day.level === highest)
  return { level, rise: first ? { day: first.valid_on, level: highest } : null }
}
