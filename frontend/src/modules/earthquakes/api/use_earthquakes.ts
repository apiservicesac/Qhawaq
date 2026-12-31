import { keepPreviousData, useQuery } from '@tanstack/react-query'
import { api } from '@/lib/api'
import { DAYS_IN_VIEW, MINUTE_MS } from '@/lib/constants'
import { addDays, today } from '@/lib/days'
import { useDebounced } from '@/hooks/use_debounced'
import { useMapState } from '@/modules/map'
import { MOST_EARTHQUAKES } from '../lib/constants'
import { useFiltersStore } from '../stores/filters_store'
import type { Earthquake } from '../types/earthquakes.types'

const SETTLE_MS = 300

// Those of the chosen period, counted back from the last day in view.
export function useEarthquakes() {
  const { start, overlays } = useMapState()
  const period = useFiltersStore(state => state.period)
  const magnitude = useDebounced(useFiltersStore(state => state.magnitude), SETTLE_MS)
  const lastInView = addDays(start, DAYS_IN_VIEW - 1)
  const end = lastInView < today() ? lastInView : today()
  const searchParams = { start: addDays(end, 1 - Number(period)), end, minimum_magnitude: magnitude, limit: MOST_EARTHQUAKES }
  return useQuery({
    queryKey:        ['earthquakes', searchParams],
    enabled:         overlays.includes('earthquakes'),
    placeholderData: keepPreviousData,
    refetchInterval: 2 * MINUTE_MS,
    queryFn:         ({ signal }) => api.get('earthquakes', { searchParams, signal }).json<Earthquake[]>(),
  })
}
