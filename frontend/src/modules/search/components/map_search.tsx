import { useNavigate } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import PlaceSearch from './place_search'

// The search of the top bar: what it finds opens in the map.
export default function MapSearch() {
  const { t } = useTranslation('search')
  const navigate = useNavigate()
  return (
    <PlaceSearch label={t('label')} placeholder={t('placeholder')} shortcut
      onChoose={place => void navigate(`/?latitude=${place.latitude}&longitude=${place.longitude}`, { state: { focus: true } })} />
  )
}
