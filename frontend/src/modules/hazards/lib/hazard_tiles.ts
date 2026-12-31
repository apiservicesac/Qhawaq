import { env } from '@/config/env'
import type { HazardKind } from '../types/hazards.types'

export function hazardQuery(kind: HazardKind, day: string): string {
  return `?kind=${kind}&day=${day}`
}

export function hazardTilesAddress(kind: HazardKind, day: string): string {
  return `${env.TILES_BASE}/hazards/{z}/{x}/{y}${hazardQuery(kind, day)}`
}
