import { KILOMETERS_PER_HOUR } from './constants'

export function kilometersPerHour(metersPerSecond: number): number {
  return metersPerSecond * KILOMETERS_PER_HOUR
}
