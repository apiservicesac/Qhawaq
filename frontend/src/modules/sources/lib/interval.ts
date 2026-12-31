import { INTERVAL_UNITS } from './constants'

// The largest unit that says the interval in a whole number.
export function readInterval(seconds: number) {
  const unit = INTERVAL_UNITS.find(candidate => seconds >= candidate.seconds && seconds % candidate.seconds === 0)
  const { name, seconds: length } = unit ?? INTERVAL_UNITS[INTERVAL_UNITS.length - 1]
  return { unit: name, count: Math.max(1, Math.round(seconds / length)) }
}
