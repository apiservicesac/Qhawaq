import { useDays } from '../api/use_days'

// Any layer is enough for a day to be worth choosing.
export function useKnownDays() {
  const days = [...new Set([...(useDays().data?.values() ?? [])].flat())].sort()
  return { first: days[0], isKnown: (day: string) => days.includes(day) }
}
