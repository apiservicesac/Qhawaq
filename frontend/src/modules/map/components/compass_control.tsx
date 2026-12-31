import { useMap } from '@vis.gl/react-maplibre'
import { useTranslation } from 'react-i18next'
import { useBearing } from '../hooks/use_bearing'
import { useMapState } from '../hooks/use_map_state'
import CompassIcon from './compass_icon'
import MapControl from './map_control'

export default function CompassControl() {
  const { t } = useTranslation('map')
  const { current: map } = useMap()
  const { isTilted } = useMapState()
  const bearing = useBearing()
  return (
    <MapControl icon={CompassIcon} label={t('to_north')} style={{ rotate: `${-bearing}deg` }}
      onClick={() => map?.easeTo({ bearing: 0, pitch: isTilted ? map.getPitch() : 0 })} />
  )
}
