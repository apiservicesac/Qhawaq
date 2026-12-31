import { useTranslation } from 'react-i18next'
import { MapPinIcon } from 'lucide-react'
import Button from '@/components/button'
import { PlaceSearch } from '@/modules/search'
import { usePlaceName } from '../api/use_place_name'
import FilterButton from './filter_button'

export default function PlaceFilter({ code, onChange }: { code: string | null; onChange: (code: string | null) => void }) {
  const { t } = useTranslation('downloads')
  const name = usePlaceName(code)
  return (
    <FilterButton label={t('place')} value={code ? name ?? code : t('whole_country')} icon={MapPinIcon}>
      {close => (
        <div className="grid gap-3">
          <PlaceSearch label={t('search_place')} placeholder={t('search_place')} byName onChoose={place => { onChange(place.code); close() }} />
          <Button variant="secondary" size="small" onClick={() => { onChange(null); close() }}>{t('whole_country')}</Button>
        </div>
      )}
    </FilterButton>
  )
}
