import { useTranslation } from 'react-i18next'
import { DownloadIcon, MapIcon } from 'lucide-react'
import Button from '@/components/button'
import ButtonLink from '@/components/button_link'
import { DAYS_IN_VIEW } from '@/lib/constants'
import { addDays } from '@/lib/days'
import { useDownload } from '@/modules/downloads'
import { HIGHEST_LEVEL } from '@/modules/hazards'
import type { MapPoint } from '@/modules/map'
import { daySummary } from '../lib/day_summary'
import { namedPlaces } from '../lib/named_places'
import { placeAddress } from '../lib/place_address'
import type { Place, PlaceDay } from '../types/place.types'
import DayMap from './day_map'
import DaySummary from './day_summary'

export default function HistorySide({ point, places, day, end }: { point: MapPoint; places: Place[]; day: PlaceDay; end: string }) {
  const { t } = useTranslation('place')
  const download = useDownload()
  const summary = daySummary(day, HIGHEST_LEVEL)
  const layer = summary.worst?.kind ?? 'gully'
  const request = { start: addDays(end, 1 - DAYS_IN_VIEW), end, format: 'csv' as const, place: namedPlaces(places).district?.code }
  return (
    <aside className="flex min-w-0 flex-col gap-5 max-shell:px-4 max-shell:pb-6">
      <section className="overflow-hidden rounded-lg border border-border bg-card">
        <DayMap key={`${point.latitude},${point.longitude}`} point={point} kind={summary.worst?.kind ?? null} day={day.day} />
        <DaySummary summary={summary} />
      </section>
      <ButtonLink icon={MapIcon} to={placeAddress('/', point, { start: day.day, layer })}>{t('see_day_on_map')}</ButtonLink>
      <Button variant="secondary" icon={DownloadIcon} loading={download.isPending} onClick={() => download.mutate({ ...request, datasets: ['cells'] })}>
        {t('download_history')}
      </Button>
    </aside>
  )
}
