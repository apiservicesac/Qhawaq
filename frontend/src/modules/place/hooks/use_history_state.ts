import { useQueryParams } from '@/hooks/use_query_params'
import { DAYS_IN_VIEW } from '@/lib/constants'
import { addDays, isDay, today } from '@/lib/days'
import type { MapPoint } from '@/modules/map'

function readPoint(params: URLSearchParams): MapPoint | null {
  if (!params.get('latitude') || !params.get('longitude')) return null
  const [latitude, longitude] = [Number(params.get('latitude')), Number(params.get('longitude'))]
  return Number.isFinite(latitude) && Number.isFinite(longitude) ? { latitude, longitude } : null
}

// The week shown ends in `end`; `day` is the one people read.
export function useHistoryState() {
  const [params, update] = useQueryParams()
  const [wantedEnd, wantedDay] = [params.get('end'), params.get('day')]
  const end = isDay(wantedEnd) && wantedEnd <= today() ? wantedEnd : today()
  const day = isDay(wantedDay) && wantedDay <= end && wantedDay > addDays(end, -DAYS_IN_VIEW) ? wantedDay : end
  return {
    point: readPoint(params),
    end,
    day,
    endOn: (next: string) => update({ end: next === today() ? null : next, day: null }),
    read:  (next: string) => update({ day: next === end ? null : next }),
  }
}
