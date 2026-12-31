import i18next, { translateIn } from '@/lib/i18n'
import type { Dataset } from '../types/downloads.types'

const translate = translateIn('downloads')

// A dataset the API adds shows its own title until it has a text here.
export function datasetName({ name, title }: Pick<Dataset, 'name' | 'title'>): string {
  return i18next.exists(`downloads:names.${name}`) ? translate(`names.${name}`) : title
}

export function datasetDetail({ name }: Pick<Dataset, 'name'>): string {
  return i18next.exists(`downloads:details.${name}`) ? translate(`details.${name}`) : ''
}
