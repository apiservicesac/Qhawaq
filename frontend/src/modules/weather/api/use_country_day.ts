import { useQuery } from '@tanstack/react-query'
import { api } from '@/lib/api'
import { MINUTE_MS } from '@/lib/constants'
import type { CountryDay } from '../types/weather.types'

export function useCountryDay(day: string | null) {
  return useQuery({
    queryKey:  ['country_day', day],
    enabled:   day !== null,
    staleTime: 10 * MINUTE_MS,
    queryFn:   () => api.get(`days/${day}`).json<CountryDay>(),
  })
}
