import { useTranslation } from 'react-i18next'
import { usePlaceNames } from '../api/use_place_names'
import type { useSearch } from '../hooks/use_search'
import type { FoundPlace } from '../types/search.types'
import SearchOption from './search_option'

export default function SearchResults({ byName, listId, search, options, marked, onMark, onChoose }: {
  byName:   boolean
  listId:   string
  search:   ReturnType<typeof useSearch>
  options:  FoundPlace[]
  marked:   number
  onMark:   (index: number) => void
  onChoose: (place: FoundPlace) => void
}) {
  const { t } = useTranslation('search')
  const names = usePlaceNames()
  return (
    <div className="absolute inset-x-0 top-full z-50 mt-1.5 rounded-lg border border-border bg-card p-2 shadow-overlay">
      <div id={listId} role="listbox" aria-label={t('places')}>
        {options.map((place, index) => (
          <SearchOption key={place.code} id={`${listId}-${index}`} place={place} names={names} marked={index === marked}
            onMark={() => onMark(index)} onChoose={() => onChoose(place)} />
        ))}
      </div>
      {search.isEmpty && <p role="status" className="px-3 py-3.5">{t('nothing')}</p>}
      {search.isFailed && <p role="status" className="px-3 py-3.5">{t('failed')}</p>}
      {!byName && <p className="mt-1.5 border-t border-rule px-3 pb-1.5 pt-2.5 text-ui-meta text-muted-foreground">{t('coordinates_hint')}</p>}
    </div>
  )
}
