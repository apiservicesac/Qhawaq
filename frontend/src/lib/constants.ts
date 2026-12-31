export const MINUTE_MS = 60_000
export const HOUR_MS = 60 * MINUTE_MS

export const LANGUAGES = ['es', 'en'] as const
export type Language = typeof LANGUAGES[number]
export const DEFAULT_LANGUAGE: Language = 'es'
export const LOCALES: Record<Language, string> = { es: 'es-PE', en: 'en-US' }

export const LANGUAGE_KEY = 'qhawaq-language'
export const THEME_KEY = 'qhawaq-theme'
export const RELOADED_KEY = 'qhawaq-reloaded'

export const PERU_TIME_ZONE = 'America/Lima'
export const PERU_OFFSET = '-05:00'
export const DAYS_IN_VIEW = 7
export const DAYS_IN_WEEK = 7

export const SEARCH_DELAY_MS = 250
export const TOAST_MS = 5_000

export const REPOSITORY_URL = 'https://github.com/apiservicesac/Qhawaq'
export const GUIDE_URL = `${REPOSITORY_URL}/blob/main/docs/api.md`

// The same width as --breakpoint-shell in index.css.
export const PHONE_SCREEN = '(max-width: 899px)'
