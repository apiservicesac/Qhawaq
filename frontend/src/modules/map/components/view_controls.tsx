import { useMap } from '@vis.gl/react-maplibre'
import { useTranslation } from 'react-i18next'
import { LocateIcon } from 'lucide-react'
import { useMyLocation } from '../hooks/use_my_location'
import { COUNTRY_BOX, COUNTRY_PADDING } from '../lib/constants'
import MapControl from './map_control'
import PeruIcon from './peru_icon'
import ToolGroup from './tool_group'

const { west, south, east, north } = COUNTRY_BOX

export default function ViewControls() {
  const { t } = useTranslation('map')
  const { current: map } = useMap()
  const locate = useMyLocation()
  return (
    <ToolGroup>
      <MapControl icon={LocateIcon} label={t('my_location')} onClick={locate} />
      <MapControl icon={PeruIcon} label={t('whole_country')}
        onClick={() => map?.fitBounds([west, south, east, north], { padding: COUNTRY_PADDING, bearing: 0 })} />
    </ToolGroup>
  )
}
