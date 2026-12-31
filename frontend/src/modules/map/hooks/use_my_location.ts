import { useMap } from '@vis.gl/react-maplibre'
import { useTranslation } from 'react-i18next'
import { toast } from '@/hooks/use_toast'
import { ZOOM } from '../lib/constants'
import { useMapState } from './use_map_state'

export function useMyLocation() {
  const { t } = useTranslation('map')
  const { current: map } = useMap()
  const { choosePoint } = useMapState()
  return () => navigator.geolocation.getCurrentPosition(
    ({ coords }) => {
      choosePoint(coords)
      map?.flyTo({ center: [coords.longitude, coords.latitude], zoom: ZOOM.point })
    },
    () => toast(t('location_refused'), t('location_refused_hint')),
  )
}
