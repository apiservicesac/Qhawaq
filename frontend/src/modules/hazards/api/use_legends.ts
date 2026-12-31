import { useQuery } from '@tanstack/react-query'
import { api } from '@/lib/api'
import type { Api } from '@/lib/api.schemas'

const KIND = /kind=(\w+)/

// The colors each agency gives to its levels, by kind of hazard.
export function useLegends() {
  return useQuery({
    queryKey:  ['layers'],
    staleTime: Infinity,
    queryFn:   async () => {
      const layers = await api.get('layers').json<Api<'LayerResponse'>[]>()
      return new Map(layers.map(({ tiles, legend }) => [KIND.exec(tiles)?.[1] ?? tiles, legend]))
    },
  })
}
