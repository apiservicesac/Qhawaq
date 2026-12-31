import { HAZARD_LAYERS, useMapState } from '@/modules/map'
import type { HazardKind } from '../types/hazards.types'

export function useSelectedKind(): HazardKind | null {
  const { layer } = useMapState()
  return HAZARD_LAYERS.find(kind => kind === layer) ?? null
}
