import { useTranslation } from 'react-i18next'
import { VectorSquareIcon } from 'lucide-react'
import { MapControl, useMapState } from '@/modules/map'

export default function ZoneControl() {
  const { t } = useTranslation('zone')
  const { panel, openPanel, closePanel } = useMapState()
  const isOpen = panel === 'zone'
  return <MapControl icon={VectorSquareIcon} label={t('draw')} pressed={isOpen} onClick={() => isOpen ? closePanel() : openPanel('zone')} />
}
