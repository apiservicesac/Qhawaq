import { keepPreviousData, useQuery } from '@tanstack/react-query'
import { api } from '@/lib/api'
import type { Api } from '@/lib/api.schemas'
import { DAYS_IN_VIEW } from '@/lib/constants'
import { addDays } from '@/lib/days'
import type { MapPoint } from '@/modules/map'

export function usePlaceTimeline(point: MapPoint | null, end: string) {
  return useQuery({
    queryKey:        ['place_timeline', point, end],
    enabled:         point !== null,
    placeholderData: keepPreviousData,
    queryFn:         ({ signal }) => api.get('place/timeline', {
      searchParams: { ...point, start: addDays(end, 1 - DAYS_IN_VIEW), end }, signal,
    }).json<Api<'PlaceTimelineResponse'>>(),
  })
}
