import { useQueries } from '@tanstack/react-query'
import { placesOfLevelQuery } from './places_of_level_query'

// The name of every department and province by its code, to say where a place is.
export function usePlaceNames(): Map<string, string> {
  return useQueries({
    queries: [placesOfLevelQuery('department'), placesOfLevelQuery('province')],
    combine: results => new Map(results.flatMap(result => result.data ?? []).map(place => [place.code, place.name])),
  })
}
