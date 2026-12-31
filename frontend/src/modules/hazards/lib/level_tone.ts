import type { Tone } from '@/lib/tone'
import type { HazardKind } from '../types/hazards.types'

const TONES: Record<HazardKind, Tone[]> = {
  gully:       ['info', 'warning', 'warning', 'danger'],
  river_flood: ['info', 'warning', 'danger'],
  wildfire:    ['success', 'info', 'warning', 'danger', 'danger'],
  weather:     ['info', 'warning', 'warning', 'danger'],
}

export function toneOfLevel(kind: HazardKind, level: number): Tone {
  return TONES[kind][level - 1] ?? 'neutral'
}
