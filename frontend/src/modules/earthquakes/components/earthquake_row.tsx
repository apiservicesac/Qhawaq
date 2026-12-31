import { useMap } from '@vis.gl/react-maplibre'
import { useTranslation } from 'react-i18next'
import { useFormat } from '@/hooks/use_format'
import { dayOf } from '@/lib/days'
import { shortReference } from '../lib/reference'
import { useFiltersStore } from '../stores/filters_store'
import type { Earthquake } from '../types/earthquakes.types'

export default function EarthquakeRow({ earthquake }: { earthquake: Earthquake }) {
  const { t } = useTranslation('earthquakes')
  const format = useFormat()
  const { main: map } = useMap()
  const choose = useFiltersStore(state => state.choose)
  const { code, magnitude, occurred_at, depth_kilometers, reference, latitude, longitude } = earthquake
  const moment = `${format.dayShort(dayOf(occurred_at))}, ${format.hour(occurred_at)}`
  const show = () => {
    choose(code)
    map?.easeTo({ center: [longitude, latitude] })
  }
  return (
    <li className="border-t border-rule [contain-intrinsic-size:auto_61px] [content-visibility:auto]">
      <button type="button" onClick={show} className="flex min-h-15 w-full items-center gap-3 rounded-md py-2 text-left text-ui-small hover:bg-accent">
        <span className="grid size-9.5 shrink-0 place-items-center rounded-md bg-band font-semibold text-primary">
          {magnitude === null ? '?' : format.number(magnitude, 1)}
        </span>
        <span className="min-w-0">
          <span className="block truncate font-semibold">{shortReference(reference)}</span>
          <span className="block text-ui-meta text-muted-foreground">
            {depth_kilometers === null ? moment : t('moment_and_depth', { moment, kilometers: format.number(depth_kilometers) })}
          </span>
        </span>
      </button>
    </li>
  )
}
