import { useTranslation } from 'react-i18next'
import { RulerIcon } from 'lucide-react'
import { MapControl, useMapState } from '@/modules/map'

export default function MeasureControl() {
  const { t } = useTranslation('measure')
  const { panel, openPanel, closePanel } = useMapState()
  const isOpen = panel === 'measure'
  return <MapControl icon={RulerIcon} label={t('title')} pressed={isOpen} onClick={() => isOpen ? closePanel() : openPanel('measure')} />
}
