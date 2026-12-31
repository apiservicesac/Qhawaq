import { momentAt } from '@/lib/days'
import { CLOUDS_ADDRESS, CLOUDS_TILES, PAST_CLOUDS_HOUR } from './constants'

// The last image, or the one of early afternoon when the day is over.
export function cloudsAddress(day: string, today: string): string {
  const moment = day < today ? momentAt(day, PAST_CLOUDS_HOUR).toISOString().replace('.000', '') : 'default'
  return `${CLOUDS_ADDRESS}/${moment}/${CLOUDS_TILES}`
}
