import { useTranslation } from 'react-i18next'
import Badge from '@/components/badge'
import { useFormat } from '@/hooks/use_format'
import { HazardBadge } from '@/modules/hazards'
import type { PlaceEvent } from '../types/place.types'

export default function EventBadge({ event: { kind, level, magnitude, precipitation_millimeters: millimeters } }: { event: PlaceEvent }) {
  const { t } = useTranslation('place')
  const format = useFormat()
  if (kind === 'natural_event') return null
  if (kind === 'heavy_rain') return millimeters === null ? null : <Badge tone="info">{format.number(millimeters)} mm</Badge>
  if (kind === 'earthquake') return magnitude === null ? null : <Badge tone="info">{t('magnitude', { magnitude: format.number(magnitude, 1) })}</Badge>
  return <HazardBadge kind={kind} level={level} />
}
