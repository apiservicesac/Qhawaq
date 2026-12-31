import { useQuery } from '@tanstack/react-query'
import { api } from '@/lib/api'
import type { Dataset } from '../types/downloads.types'

export function useDatasets() {
  return useQuery({ queryKey: ['datasets'], staleTime: Infinity, queryFn: () => api.get('downloads').json<Dataset[]>() })
}
