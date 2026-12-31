// Every t('...') is checked against the Spanish texts: a key that does not exist fails tsc.
import type common from '@/locales/es/common.json'
import type developers from '@/locales/es/developers.json'
import type downloads from '@/locales/es/downloads.json'
import type earthquakes from '@/locales/es/earthquakes.json'
import type errors from '@/locales/es/errors.json'
import type hazards from '@/locales/es/hazards.json'
import type map from '@/locales/es/map.json'
import type measure from '@/locales/es/measure.json'
import type place from '@/locales/es/place.json'
import type satellite from '@/locales/es/satellite.json'
import type search from '@/locales/es/search.json'
import type shell from '@/locales/es/shell.json'
import type sources from '@/locales/es/sources.json'
import type weather from '@/locales/es/weather.json'
import type zone from '@/locales/es/zone.json'

declare module 'i18next' {
  interface CustomTypeOptions {
    defaultNS: 'common'
    resources: {
      common:      typeof common
      developers:  typeof developers
      downloads:   typeof downloads
      earthquakes: typeof earthquakes
      errors:      typeof errors
      hazards:     typeof hazards
      map:         typeof map
      measure:     typeof measure
      place:       typeof place
      satellite:   typeof satellite
      search:      typeof search
      shell:       typeof shell
      sources:     typeof sources
      weather:     typeof weather
      zone:        typeof zone
    }
  }
}
