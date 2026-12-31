import type { Place } from '../types/place.types'

export function namedPlaces(places: Place[]) {
  const named = (level: Place['level']) => places.find(place => place.level === level)
  return { department: named('department'), province: named('province'), district: named('district') }
}
