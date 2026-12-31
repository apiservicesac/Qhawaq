import { useFormat } from '@/hooks/use_format'
import { RAIN_BAR } from '../lib/constants'
import type { ForecastDay } from '../lib/forecast_days'

export default function NextDay({ forecast: { day, highest, lowest, millimeters }, wettest }: { forecast: ForecastDay; wettest: number }) {
  const format = useFormat()
  const height = Math.max(RAIN_BAR.least, (millimeters / wettest) * RAIN_BAR.height)
  return (
    <li className="grid justify-items-center gap-0.5 text-ui-meta">
      <span className="text-muted-foreground">{format.weekday(day)}</span>
      <span className="font-semibold">{format.number(highest)}°</span>
      <span className="text-muted-foreground">{format.number(lowest)}°</span>
      <span aria-hidden className="flex w-4.5 items-end rounded-xs bg-table-head" style={{ height: RAIN_BAR.height }}>
        <span className="w-full rounded-xs bg-hexagon-mid" style={{ height }} />
      </span>
      <span>{format.number(millimeters)}</span>
    </li>
  )
}
