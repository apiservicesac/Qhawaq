import { useMemo } from 'react'
import { useTranslation } from 'react-i18next'
import { MapThumbnail, useDays, useMapState } from '@/modules/map'
import { useCountryAreas } from '../api/use_country_areas'
import { useLegend } from '../hooks/use_legend'
import { createAreasPainter } from '../lib/areas_painter'
import type { HazardKind } from '../types/hazards.types'

export default function HazardThumbnail({ kind }: { kind: HazardKind }) {
  const { t } = useTranslation('hazards')
  const { start } = useMapState()
  const days = useDays().data
  const legend = useLegend(kind)
  const hasBulletin = days?.get(kind)?.includes(start) ?? false
  const areas = useCountryAreas(kind, start, hasBulletin).data
  const paint = useMemo(() => areas ? createAreasPainter(areas, legend) : null, [areas, legend])
  const isCalm = areas?.every(({ level }) => kind === 'wildfire' ? level <= 1 : level === 0)
  const note = days && !hasBulletin ? t('no_data') : isCalm ? t(`calm.${kind}`) : null
  return (
    <>
      <MapThumbnail paint={paint} />
      {note && (
        <span className="absolute left-1/2 top-1/2 -translate-x-1/2 -translate-y-1/2 whitespace-nowrap rounded-sm bg-card px-2 py-0.5 text-ui-note font-semibold text-subtle-foreground">
          {note}
        </span>
      )}
    </>
  )
}
