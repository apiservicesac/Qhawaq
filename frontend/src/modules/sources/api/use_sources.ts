import { useQuery } from '@tanstack/react-query'
import { api } from '@/lib/api'
import type { Api } from '@/lib/api.schemas'
import { MINUTE_MS } from '@/lib/constants'

export function useSources() {
  return useQuery({
    queryKey:        ['sources'],
    refetchInterval: MINUTE_MS,
    queryFn:         () => api.get('sources').json<Api<'SourceResponse'>[]>(),
  })
}
