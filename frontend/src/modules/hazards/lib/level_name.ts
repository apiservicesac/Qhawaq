import { translateIn } from '@/lib/i18n'
import { HIGHEST_LEVEL } from './constants'
import type { HazardKind } from '../types/hazards.types'

const translate = translateIn('hazards')

// The wildfire index has words for its levels, the other hazards a number.
export function shortLevel(kind: HazardKind, level: number): string {
  return kind === 'wildfire' ? translate(`wildfire_levels.${level}`) : String(level)
}

export function fullLevel(kind: HazardKind, level: number): string {
  return kind === 'wildfire' ? shortLevel(kind, level) : translate('level_of', { level, highest: HIGHEST_LEVEL[kind] })
}
