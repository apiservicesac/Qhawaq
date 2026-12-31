import { keepPreviousData, useQuery } from '@tanstack/react-query'
import { api } from '@/lib/api'
import { LEVEL_ORDER, MOST_RESULTS, SHORTEST_SEARCH } from '../lib/constants'
import type { Place } from '../types/search.types'

const byLevel = (first: Place, second: Place) => LEVEL_ORDER.indexOf(first.level) - LEVEL_ORDER.indexOf(second.level)

export function usePlaces(name: string) {
  return useQuery({
    queryKey:        ['places', name],
    enabled:         name.trim().length >= SHORTEST_SEARCH,
    placeholderData: keepPreviousData,
    staleTime:       Infinity,
    queryFn:         async ({ signal }) => {
      const found = await api.get('places', { searchParams: { name: name.trim() }, signal }).json<Place[]>()
      return found.sort(byLevel).slice(0, MOST_RESULTS)
    },
  })
}
