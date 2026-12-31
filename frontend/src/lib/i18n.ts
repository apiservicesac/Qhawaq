import i18next from 'i18next'
import { initReactI18next } from 'react-i18next'
import { DEFAULT_LANGUAGE, LANGUAGE_KEY, LANGUAGES, type Language } from '@/lib/constants'
import enCommon from '@/locales/en/common.json'
import enDevelopers from '@/locales/en/developers.json'
import enDownloads from '@/locales/en/downloads.json'
import enEarthquakes from '@/locales/en/earthquakes.json'
import enErrors from '@/locales/en/errors.json'
import enHazards from '@/locales/en/hazards.json'
import enMap from '@/locales/en/map.json'
import enMeasure from '@/locales/en/measure.json'
import enPlace from '@/locales/en/place.json'
import enSatellite from '@/locales/en/satellite.json'
import enSearch from '@/locales/en/search.json'
import enShell from '@/locales/en/shell.json'
import enSources from '@/locales/en/sources.json'
import enWeather from '@/locales/en/weather.json'
import enZone from '@/locales/en/zone.json'
import esCommon from '@/locales/es/common.json'
import esDevelopers from '@/locales/es/developers.json'
import esDownloads from '@/locales/es/downloads.json'
import esEarthquakes from '@/locales/es/earthquakes.json'
import esErrors from '@/locales/es/errors.json'
import esHazards from '@/locales/es/hazards.json'
import esMap from '@/locales/es/map.json'
import esMeasure from '@/locales/es/measure.json'
import esPlace from '@/locales/es/place.json'
import esSatellite from '@/locales/es/satellite.json'
import esSearch from '@/locales/es/search.json'
import esShell from '@/locales/es/shell.json'
import esSources from '@/locales/es/sources.json'
import esWeather from '@/locales/es/weather.json'
import esZone from '@/locales/es/zone.json'

function firstLanguage(): Language {
  const wanted = localStorage.getItem(LANGUAGE_KEY) ?? navigator.language.slice(0, 2)
  return LANGUAGES.find(language => language === wanted) ?? DEFAULT_LANGUAGE
}

i18next.on('languageChanged', language => {
  document.documentElement.lang = language
  localStorage.setItem(LANGUAGE_KEY, language)
})

void i18next.use(initReactI18next).init({
  resources: {
    es: {
      common: esCommon, developers: esDevelopers, downloads: esDownloads, earthquakes: esEarthquakes, errors: esErrors,
      hazards: esHazards, map: esMap, measure: esMeasure, place: esPlace, satellite: esSatellite, search: esSearch, shell: esShell,
      sources: esSources, weather: esWeather, zone: esZone,
    },
    en: {
      common: enCommon, developers: enDevelopers, downloads: enDownloads, earthquakes: enEarthquakes, errors: enErrors,
      hazards: enHazards, map: enMap, measure: enMeasure, place: enPlace, satellite: enSatellite, search: enSearch, shell: enShell,
      sources: enSources, weather: enWeather, zone: enZone,
    },
  },
  lng:           firstLanguage(),
  defaultNS:     'common',
  fallbackLng:   DEFAULT_LANGUAGE,
  interpolation: { escapeValue: false },
})

export default i18next

type LooseTranslate = (key: string, options?: Record<string, unknown>) => string

// For a key built from data (`names.${kind}`), which tsc cannot match against the texts.
export function translateIn(namespace: string): LooseTranslate {
  return (key, options) => (i18next.t as unknown as LooseTranslate)(key, { ns: namespace, ...options })
}
