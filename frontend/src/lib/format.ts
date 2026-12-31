import { LOCALES, PERU_TIME_ZONE, type Language } from '@/lib/constants'

type DateParts = Record<'weekday' | 'day' | 'month' | 'year', string>

const capitalized = (text: string) => text.charAt(0).toUpperCase() + text.slice(1)
const noon = (day: string) => new Date(`${day}T12:00:00-05:00`)

function partsOf(locale: string, day: string, options: Intl.DateTimeFormatOptions): DateParts {
  const formatter = new Intl.DateTimeFormat(locale, { timeZone: PERU_TIME_ZONE, ...options })
  const parts = Object.fromEntries(formatter.formatToParts(noon(day)).map(part => [part.type, part.value]))
  const { weekday = '', day: number = '', month = '', year = '' } = parts
  return { weekday, day: number, month: month.replace('.', ''), year }
}

// Dates and numbers as each language writes them. English puts the month first.
const KILOMETER = 1000
const DECIMALS_UNDER_KILOMETERS = 100

export function createFormat(language: Language) {
  const locale = LOCALES[language]
  const monthFirst = language === 'en'
  const dayAndMonth = ({ day, month }: DateParts) => monthFirst ? `${month} ${day}` : `${day} ${month}`
  const withWeekday = (parts: DateParts) => `${parts.weekday}${monthFirst ? ',' : ''} ${dayAndMonth(parts)}`

  const number = (value: number, decimals = 0) => new Intl.NumberFormat(locale, {
    minimumFractionDigits: decimals, maximumFractionDigits: decimals, signDisplay: 'negative',
  }).format(value)

  return {
    weekday: (day: string) => partsOf(locale, day, { weekday: 'short' }).weekday.replace('.', ''),
    dayNumber: (day: string) => String(Number(day.slice(8))),
    dayShort: (day: string) => dayAndMonth(partsOf(locale, day, { day: 'numeric', month: 'short' })),
    dayLong: (day: string) => withWeekday(partsOf(locale, day, { weekday: 'long', day: 'numeric', month: 'short' })),
    dayWithYear: (day: string) => {
      const parts = partsOf(locale, day, { weekday: 'long', day: 'numeric', month: 'short', year: 'numeric' })
      return `${withWeekday(parts)}${monthFirst ? ',' : ''} ${parts.year}`
    },
    dayTitle: (day: string) => capitalized(
      new Intl.DateTimeFormat(locale, { timeZone: PERU_TIME_ZONE, weekday: 'long', day: 'numeric', month: 'long' })
        .format(noon(day)).replace(monthFirst ? '' : ',', ''),
    ),
    month: (day: string) => {
      const { month, year } = partsOf(locale, day, { month: 'long', year: 'numeric' })
      return `${capitalized(month)} ${year}`
    },
    hour: (moment: Date | string) => new Intl.DateTimeFormat(locale, {
      timeZone: PERU_TIME_ZONE, hour: '2-digit', minute: '2-digit', hourCycle: 'h23',
    }).format(new Date(moment)),
    number,
    distance: (meters: number) => {
      if (meters < KILOMETER) return `${number(meters)} m`
      const kilometers = meters / KILOMETER
      return `${number(kilometers, kilometers < DECIMALS_UNDER_KILOMETERS && !Number.isInteger(kilometers) ? 1 : 0)} km`
    },
  }
}

export type Format = ReturnType<typeof createFormat>
