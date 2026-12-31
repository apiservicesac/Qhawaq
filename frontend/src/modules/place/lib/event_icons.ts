import type * as React from 'react'
import { ActivityIcon, CloudRainIcon, StarIcon } from 'lucide-react'
import { HAZARD_ICONS } from '@/modules/hazards'
import type { PlaceEvent } from '../types/place.types'

export const EVENT_ICONS: Record<PlaceEvent['kind'], React.ElementType> = {
  ...HAZARD_ICONS, earthquake: ActivityIcon, heavy_rain: CloudRainIcon, natural_event: StarIcon,
}
