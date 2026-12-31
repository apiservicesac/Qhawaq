import { useTranslation } from 'react-i18next'
import Switch from '@/components/switch'
import { cn } from '@/lib/utils'
import { useMapState } from '../hooks/use_map_state'
import type { Limit } from '../types/map.types'

const LINES: Record<Limit, string> = { departments: 'border-t-3', provinces: 'border-t-2', districts: 'border-t-2 border-dashed' }

export default function LimitOption({ limit }: { limit: Limit }) {
  const { t } = useTranslation('map')
  const { limits, showLimit } = useMapState()
  const name = t(`limit_names.${limit}`)
  return (
    <div className="flex min-h-10.5 items-center gap-3 text-ui-small font-medium">
      <span aria-hidden className={cn('w-6.5 shrink-0 border-foreground', LINES[limit])} />
      <span className="min-w-0 flex-1">{name}</span>
      <Switch label={name} checked={limits.includes(limit)} onChange={shown => showLimit(limit, shown)} />
    </div>
  )
}
