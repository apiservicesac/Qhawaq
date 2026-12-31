import { useMap } from '@vis.gl/react-maplibre'
import { useTranslation } from 'react-i18next'
import { MinusIcon, PlusIcon } from 'lucide-react'
import CompassControl from './compass_control'
import MapControl from './map_control'
import ToolGroup from './tool_group'

export default function ZoomControls() {
  const { t } = useTranslation('map')
  const { current: map } = useMap()
  return (
    <ToolGroup>
      <MapControl icon={PlusIcon} label={t('zoom_in')} onClick={() => map?.zoomIn()} className="max-shell:hidden" />
      <MapControl icon={MinusIcon} label={t('zoom_out')} onClick={() => map?.zoomOut()} className="max-shell:hidden" />
      <CompassControl />
    </ToolGroup>
  )
}
