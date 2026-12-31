import { useTranslation } from 'react-i18next'
import { XIcon } from 'lucide-react'
import IconButton from '@/components/icon_button'
import { useFormat } from '@/hooks/use_format'
import { cn } from '@/lib/utils'
import { useMapState } from '../hooks/use_map_state'
import { FORECAST_LAYERS, HAZARD_LAYERS, OVERLAYS } from '../lib/constants'
import LayerGroup from './layer_group'
import OverlayOption from './overlay_option'

export default function LayersPanel({ open, squeezed, hidden, onClose }: {
  open: boolean; squeezed: boolean; hidden: boolean; onClose: () => void
}) {
  const { t } = useTranslation('map')
  const format = useFormat()
  const { start, isPast } = useMapState()
  return (
    <aside aria-label={t('layers_panel')}
      className={cn('flex min-w-0 flex-col gap-4.5 overflow-y-auto bg-card px-5 py-4.5 max-shell:fixed max-shell:inset-x-0 max-shell:bottom-0 max-shell:z-30 max-shell:rounded-t-xl max-shell:px-4 max-shell:shadow-sheet shell:rounded-lg shell:border shell:border-border',
        !open && 'max-shell:hidden', squeezed && 'shell:max-wide:hidden', hidden && 'shell:hidden')}>
      <IconButton icon={XIcon} label={t('close_layers')} onClick={onClose} className="absolute right-2 top-2 shell:hidden" />
      <LayerGroup title={isPast ? t('hazards_of', { day: format.dayShort(start) }) : t('hazards_today')} layers={HAZARD_LAYERS} />
      <LayerGroup title={isPast ? t('weather_of_day') : t('forecast')}
        layers={isPast ? FORECAST_LAYERS.filter(layer => layer !== 'rain_week') : FORECAST_LAYERS} />
      <div className="border-t border-rule pt-3.5">
        <h2 className="pb-0.5 text-ui-lead">{t('add_to_map')}</h2>
        {OVERLAYS.map(overlay => <OverlayOption key={overlay.id} overlay={overlay} />)}
      </div>
    </aside>
  )
}
