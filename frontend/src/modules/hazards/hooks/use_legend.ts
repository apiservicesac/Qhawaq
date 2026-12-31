import { useLegends } from '../api/use_legends'
import type { HazardKind, LegendClass } from '../types/hazards.types'

const EMPTY: LegendClass[] = []

export function useLegend(kind: HazardKind): LegendClass[] {
  return useLegends().data?.get(kind) ?? EMPTY
}
