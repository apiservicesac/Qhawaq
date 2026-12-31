import { useQuery } from '@tanstack/react-query'
import { api } from '@/lib/api'
import { MINUTE_MS } from '@/lib/constants'
import type { MapPoint } from '@/modules/map'
import type { Lookup } from '../types/place.types'

export function useLookup(point: MapPoint | null) {
  return useQuery({
    queryKey:        ['lookup', point],
    enabled:         point !== null,
    refetchInterval: 10 * MINUTE_MS,
    queryFn:         ({ signal }) => api.get('place', { searchParams: { ...point }, signal }).json<Lookup>(),
  })
}
