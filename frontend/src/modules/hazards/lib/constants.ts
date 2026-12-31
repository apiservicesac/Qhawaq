import type * as React from 'react'
import { FlameIcon, TriangleAlertIcon, WavesIcon } from 'lucide-react'
import GullyIcon from '@/components/gully_icon'
import type { HazardKind } from '../types/hazards.types'

export const HAZARD_ICONS: Record<HazardKind, React.ElementType> = {
  gully: GullyIcon, river_flood: WavesIcon, wildfire: FlameIcon, weather: TriangleAlertIcon,
}
export const HIGHEST_LEVEL: Record<HazardKind, number> = { gully: 4, river_flood: 3, wildfire: 5, weather: 4 }

export const HAZARD_TILES_LAYER = 'hazards'
