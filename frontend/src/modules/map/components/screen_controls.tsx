import { useTranslation } from 'react-i18next'
import { ImageDownIcon, MaximizeIcon, MinimizeIcon } from 'lucide-react'
import { useMapPicture } from '../hooks/use_map_picture'
import MapControl from './map_control'
import ToolGroup from './tool_group'

export default function ScreenControls({ isFilled, onFill }: { isFilled: boolean; onFill: () => void }) {
  const { t } = useTranslation('map')
  const savePicture = useMapPicture()
  return (
    <ToolGroup>
      <MapControl icon={isFilled ? MinimizeIcon : MaximizeIcon} label={t('fill_screen')} pressed={isFilled} onClick={onFill} />
      <MapControl icon={ImageDownIcon} label={t('save_picture')} onClick={savePicture} />
    </ToolGroup>
  )
}
