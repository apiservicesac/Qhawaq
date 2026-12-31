import { useTranslation } from 'react-i18next'
import { MapPinIcon } from 'lucide-react'
import IconTile from '@/components/icon_tile'
import { cn } from '@/lib/utils'
import { placeLevel, placesAbove } from '../lib/place_code'
import type { FoundPlace } from '../types/search.types'

export default function SearchOption({ id, place, names, marked, onMark, onChoose }: {
  id: string; place: FoundPlace; names: Map<string, string>; marked: boolean; onMark: () => void; onChoose: () => void
}) {
  const { t } = useTranslation('search')
  const above = placesAbove(place.code).map(code => names.get(code)).filter(Boolean)
  return (
    <button type="button" id={id} role="option" aria-selected={marked} tabIndex={-1} onPointerMove={onMark} onClick={onChoose}
      className={cn('flex min-h-14 w-full items-center gap-3 rounded-md px-3 text-left', marked && 'bg-accent')}>
      <IconTile icon={MapPinIcon} />
      <span className="min-w-0">
        <span className="block truncate font-semibold leading-tight">{place.name}</span>
        <span className="block truncate text-ui-meta text-muted-foreground">{[t(`levels.${placeLevel(place.code)}`), ...above].join(', ')}</span>
      </span>
    </button>
  )
}
