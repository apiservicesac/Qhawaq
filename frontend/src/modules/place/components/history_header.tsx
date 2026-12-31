import type * as React from 'react'
import { Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { ChevronLeftIcon } from 'lucide-react'
import Skeleton from '@/components/skeleton'
import type { MapPoint } from '@/modules/map'
import { namedPlaces } from '../lib/named_places'
import { placeAddress } from '../lib/place_address'
import type { Place } from '../types/place.types'

export default function HistoryHeader({ point, places, children }: { point: MapPoint; places?: Place[]; children?: React.ReactNode }) {
  const { t } = useTranslation('place')
  const { department, province, district } = namedPlaces(places ?? [])
  return (
    <header className="flex items-center gap-1.5 max-shell:py-2.5 max-shell:pl-1.5 max-shell:pr-4 shell:gap-3">
      <Link to={placeAddress('/', point)} aria-label={t('back_to_card')} title={t('back_to_card')}
        className="grid size-icon-button shrink-0 place-items-center rounded-md text-muted-foreground hover:bg-accent hover:text-primary">
        <ChevronLeftIcon className="size-6" strokeWidth={2.2} aria-hidden />
      </Link>
      <div className="min-w-0 flex-1">
        {district
          ? <h1 className="truncate text-ui-dialog shell:text-ui-title-sm">{t('history_of', { place: district.name })}</h1>
          : <Skeleton className="h-8 w-64" />}
        {district && <p className="truncate text-ui-meta text-muted-foreground max-shell:hidden">{t('where', { province: province?.name, department: department?.name })}</p>}
      </div>
      {children}
    </header>
  )
}
