import { queryOptions } from '@tanstack/react-query'
import { api } from '@/lib/api'
import type { Place } from '../types/search.types'

export const placesOfLevelQuery = (level: Place['level']) => queryOptions({
  queryKey:  ['places', 'of_level', level],
  staleTime: Infinity,
  queryFn:   () => api.get('places', { searchParams: { level } }).json<Place[]>(),
})
