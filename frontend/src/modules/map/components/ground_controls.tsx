import { useTranslation } from 'react-i18next'
import { LayersIcon } from 'lucide-react'
import { useMapState } from '../hooks/use_map_state'
import { useTilt } from '../hooks/use_tilt'
import MapControl from './map_control'
import TiltIcon from './tilt_icon'
import ToolGroup from './tool_group'

export default function GroundControls({ onOpenGround }: { onOpenGround: () => void }) {
  const { t } = useTranslation('map')
  const { isTilted } = useMapState()
  const toggleTilt = useTilt()
  return (
    <ToolGroup>
      <MapControl icon={TiltIcon} label={t('view_3d')} pressed={isTilted} onClick={toggleTilt} />
      <MapControl icon={LayersIcon} label={t('ground')} aria-haspopup="dialog" onClick={onOpenGround} />
    </ToolGroup>
  )
}
