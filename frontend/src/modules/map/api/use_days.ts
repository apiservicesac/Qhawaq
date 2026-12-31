import { useQuery } from '@tanstack/react-query'
import { api } from '@/lib/api'
import type { Api } from '@/lib/api.schemas'
import { MINUTE_MS } from '@/lib/constants'

// The days each layer can be shown of.
export function useDays() {
  return useQuery({
    queryKey:        ['days'],
    refetchInterval: 5 * MINUTE_MS,
    queryFn:         async () => {
      const layers = await api.get('days').json<Api<'LayerDaysResponse'>[]>()
      return new Map(layers.map(({ layer, days }) => [layer, days]))
    },
  })
}
