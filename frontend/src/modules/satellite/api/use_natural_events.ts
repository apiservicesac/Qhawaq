import { useQuery } from '@tanstack/react-query'
import { api } from '@/lib/api'
import type { Api } from '@/lib/api.schemas'
import { DAYS_IN_VIEW } from '@/lib/constants'
import { addDays, today } from '@/lib/days'
import { useMapState } from '@/modules/map'
import { DAYS_OF_EVENTS } from '../lib/constants'

export function useNaturalEvents() {
  const { start, overlays } = useMapState()
  const lastInView = addDays(start, DAYS_IN_VIEW - 1)
  const end = lastInView < today() ? lastInView : today()
  const searchParams = { start: addDays(end, -DAYS_OF_EVENTS), end }
  return useQuery({
    queryKey: ['natural_events', searchParams],
    enabled:  overlays.includes('natural_events'),
    queryFn:  () => api.get('natural-events', { searchParams }).json<Api<'NaturalEventResponse'>[]>(),
  })
}
