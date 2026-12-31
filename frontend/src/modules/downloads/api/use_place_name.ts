import { useQuery } from '@tanstack/react-query'
import { api } from '@/lib/api'
import type { Place } from '@/modules/search'

export function usePlaceName(code: string | null): string | undefined {
  return useQuery({
    queryKey:  ['place_by_code', code],
    enabled:   code !== null,
    staleTime: Infinity,
    queryFn:   () => api.get(`places/${code}`).json<Place>(),
  }).data?.name
}
