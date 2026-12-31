const DAY_MS = 86_400_000

export interface DateRange {
  start: string
  end:   string
}

export function daysInRange({ start, end }: DateRange): number {
  return Math.round((Date.parse(end) - Date.parse(start)) / DAY_MS) + 1
}
