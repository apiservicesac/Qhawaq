import { useMap } from '@vis.gl/react-maplibre'
import { useTranslation } from 'react-i18next'
import { LocateIcon, MinusIcon, PlusIcon } from 'lucide-react'
import IconButton from '@/components/icon_button'
import { Slot } from '@/core'
import { useMyLocation } from '../hooks/use_my_location'
import { MAP_SLOTS } from '../lib/constants'
import MapControl from './map_control'

export default function MapControls() {
  const { t } = useTranslation('map')
  const { current: map } = useMap()
  const locate = useMyLocation()
  return (
    <div className="absolute right-4 top-4 z-10 grid gap-2.5 max-shell:bottom-4 max-shell:top-auto">
      <div className="overflow-hidden rounded-md border border-border bg-card shadow-overlay max-shell:hidden">
        <IconButton icon={PlusIcon} label={t('zoom_in')} onClick={() => map?.zoomIn()} className="rounded-none" />
        <IconButton icon={MinusIcon} label={t('zoom_out')} onClick={() => map?.zoomOut()} className="rounded-none border-t border-rule" />
      </div>
      <MapControl icon={LocateIcon} label={t('my_location')} onClick={locate} />
      <Slot name={MAP_SLOTS.controls} />
    </div>
  )
}
