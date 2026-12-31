import type { Api } from '@/lib/api.schemas'
import type { CountryShape } from '@/modules/map'

export type HazardKind = Api<'HazardKind'>
export type LegendClass = Api<'LegendClassResponse'>

export interface HazardArea {
  level: number
  rings: CountryShape['rings']
}
