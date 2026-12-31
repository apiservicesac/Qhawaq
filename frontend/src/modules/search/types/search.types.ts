import type { Api } from '@/lib/api.schemas'

export type Place = Api<'PlaceResponse'>

// `code` is empty when people wrote a coordinate.
export interface FoundPlace {
  code:      string
  name:      string
  latitude:  number
  longitude: number
}
