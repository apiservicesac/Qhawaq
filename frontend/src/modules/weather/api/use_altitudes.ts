import { useQuery } from '@tanstack/react-query'
import { loadAltitudes } from '../lib/altitudes'

export function useAltitudes(enabled: boolean) {
  return useQuery({ queryKey: ['altitudes'], enabled, staleTime: Infinity, queryFn: loadAltitudes })
}
