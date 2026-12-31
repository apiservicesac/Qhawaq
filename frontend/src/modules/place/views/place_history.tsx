import { Navigate } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import LoadFailed from '@/components/load_failed'
import Skeleton from '@/components/skeleton'
import TableSkeleton from '@/components/table_skeleton'
import { usePlaceTimeline } from '../api/use_place_timeline'
import HistoryDay from '../components/history_day'
import HistoryDayPicker from '../components/history_day_picker'
import HistoryHeader from '../components/history_header'
import HistorySide from '../components/history_side'
import HistoryWeek from '../components/history_week'
import { useHistoryState } from '../hooks/use_history_state'
import { namedPlaces } from '../lib/named_places'

export default function PlaceHistoryPage() {
  const { t } = useTranslation('place')
  const { point, end, day: chosen, endOn, read } = useHistoryState()
  const { data, error, refetch } = usePlaceTimeline(point, end)
  if (!point) return <Navigate to="/" replace />
  const name = namedPlaces(data?.places ?? []).district?.name
  const day = data?.days.find(candidate => candidate.day === chosen)
  const picker = <HistoryDayPicker end={end} onPick={endOn} />
  return (
    <>
      <title>{`${name ? t('history_of', { place: name }) : t('history')} | Qhawaq`}</title>
      <main className="shell:grid shell:gap-5 shell:px-6 shell:py-5">
        <HistoryHeader point={point} places={data?.places}><div className="shell:hidden">{picker}</div></HistoryHeader>
        {error && !data && <LoadFailed error={error} onRetry={refetch} className="max-shell:mx-4" />}
        {!error || data
          ? (
            <section className="flex items-center gap-4.5 border-border bg-card px-2 pb-2 pt-2.5 max-shell:border-t shell:rounded-lg shell:border shell:px-5 shell:py-2.75">
              <div className="max-shell:hidden">{picker}</div>
              {data ? <HistoryWeek days={data.days} chosen={chosen} onChoose={read} /> : <Skeleton className="h-19 flex-1" />}
            </section>
          )
          : null}
        <div className="grid items-start gap-5 wide:grid-cols-[minmax(0,1fr)_380px]">
          {day ? <HistoryDay day={day} /> : !error && <TableSkeleton rows={5} />}
          {day && data && <HistorySide point={point} places={data.places} day={day} end={end} />}
        </div>
      </main>
    </>
  )
}
