import { useDebounced } from '@/hooks/use_debounced'
import { SEARCH_DELAY_MS } from '@/lib/constants'
import { usePlaces } from '../api/use_places'
import { SHORTEST_SEARCH } from '../lib/constants'
import { readCoordinates } from '../lib/coordinates'

export function useSearch(text: string, byName: boolean) {
  const settled = useDebounced(text, SEARCH_DELAY_MS)
  const point = byName ? null : readCoordinates(text)
  const places = usePlaces(point ? '' : settled)
  const long = text.trim().length >= SHORTEST_SEARCH
  return {
    point,
    places:   point || !long ? [] : places.data ?? [],
    isEmpty:  !point && long && settled === text && places.isSuccess && !places.isPlaceholderData && places.data.length === 0,
    isFailed: !point && long && places.isError,
  }
}
