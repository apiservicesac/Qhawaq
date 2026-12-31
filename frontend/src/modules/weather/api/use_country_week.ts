import { useQuery } from '@tanstack/react-query'
import { api } from '@/lib/api'
import { MINUTE_MS } from '@/lib/constants'
import type { CountryWeek } from '../types/weather.types'

export function useCountryWeek(day: string | null) {
  return useQuery({
    queryKey:  ['country_week', day],
    enabled:   day !== null,
    staleTime: 10 * MINUTE_MS,
    queryFn:   () => api.get(`days/${day}/week`).json<CountryWeek>(),
  })
}
