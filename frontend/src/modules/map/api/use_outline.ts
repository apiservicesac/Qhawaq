import { useQuery } from '@tanstack/react-query'
import type { Polygon } from 'geojson'
import ky from 'ky'

export function useOutline() {
  return useQuery({
    queryKey:  ['outline'],
    staleTime: Infinity,
    queryFn:   () => ky.get('/map/peru.json').json<Polygon>(),
  })
}
