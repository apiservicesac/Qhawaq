import { useTranslation } from 'react-i18next'
import { useFormat } from '@/hooks/use_format'
import { dayOf } from '@/lib/days'
import { categoryName } from '@/modules/satellite'
import type { PlaceEvent } from '../types/place.types'

const INDEX_RANGE = /^(\d+)\s*-\s*(\d+)$/

export function useEventTexts(event: PlaceEvent) {
  const { t } = useTranslation(['place', 'hazards'])
  const format = useFormat()
  const { kind, label, description, source, at, read_at, expected_on } = event

  const describe = (): string[] => {
    if (kind === 'heavy_rain') return expected_on ? [t('expected_on', { day: format.dayLong(expected_on) })] : []
    if (kind === 'natural_event') return [description]
    if (kind === 'earthquake') {
      const [distance, depth] = [event.distance_kilometers, event.depth_kilometers]
      return [
        label,
        distance !== null && depth !== null && t('distance_and_depth', { distance: format.number(distance), depth: format.number(depth) }),
        description && t('intensity', { intensity: description }),
      ].filter(detail => typeof detail === 'string').filter(Boolean)
    }
    const range = INDEX_RANGE.exec(description)
    return range ? [t('index_between', { least: range[1], most: range[2] })] : [description].filter(Boolean)
  }

  const cite = (): string => {
    if (kind === 'heavy_rain' && at) return t('run_of', { agency: source.agency, hour: format.hour(at) })
    if (!read_at) return `${source.agency}.`
    return at
      ? t('read_at', { agency: source.agency, hour: format.hour(read_at) })
      : t('read_on', { agency: source.agency, day: format.dayShort(dayOf(read_at)), hour: format.hour(read_at) })
  }

  const name = (): string => {
    if (kind === 'heavy_rain' || kind === 'earthquake') return t(`events.${kind}`)
    return kind === 'natural_event' ? categoryName(label) : t(`hazards:names.${kind}`)
  }

  return { title: name(), details: describe(), note: cite() }
}
