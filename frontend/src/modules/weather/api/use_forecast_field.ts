import { useQuery } from '@tanstack/react-query'
import { api } from '@/lib/api'
import { MINUTE_MS } from '@/lib/constants'
import type { FieldData, ForecastField } from '../types/weather.types'

export function useForecastField(field: ForecastField | null) {
  return useQuery({
    queryKey:  ['forecast_field', field],
    enabled:   field !== null,
    staleTime: 10 * MINUTE_MS,
    queryFn:   () => api.get(`forecast/${field}`).json<FieldData>(),
  })
}
