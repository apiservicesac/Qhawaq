import { useState } from 'react'
import { MapProvider } from '@vis.gl/react-maplibre'
import { useTranslation } from 'react-i18next'
import { Slot } from '@/core'
import { cn } from '@/lib/utils'
import LayersPanel from '../components/layers_panel'
import MapFrame from '../components/map_frame'
import { useFilledScreen } from '../hooks/use_filled_screen'
import { useMapState } from '../hooks/use_map_state'
import { MAP_SLOTS } from '../lib/constants'

export default function MapPage() {
  const { t } = useTranslation('map')
  const { point, panel } = useMapState()
  const [layersOpen, setLayersOpen] = useState(false)
  const { isFilled, toggle } = useFilledScreen()
  const hasPanel = point !== null || (panel !== null && panel !== 'measure')
  return (
    <MapProvider>
      <title>{t('title')}</title>
      <main className={cn('grid h-[calc(100dvh-var(--spacing-topbar-phone))] min-h-0 shell:h-[calc(100dvh-var(--spacing-topbar))] shell:grid-cols-[300px_minmax(0,1fr)] shell:gap-5 shell:px-6 shell:py-5',
        hasPanel && 'shell:grid-cols-[minmax(0,1fr)_380px] wide:grid-cols-[300px_minmax(0,1fr)_380px]',
        isFilled && 'fixed inset-0 z-40 h-dvh bg-background shell:h-dvh shell:grid-cols-1 shell:gap-0 shell:p-0',
        isFilled && hasPanel && 'shell:grid-cols-[minmax(0,1fr)_380px] wide:grid-cols-[minmax(0,1fr)_380px]')}>
        <h1 className="sr-only">{t('title')}</h1>
        <LayersPanel open={layersOpen} squeezed={hasPanel} hidden={isFilled} onClose={() => setLayersOpen(false)} />
        <MapFrame isFilled={isFilled} onFill={toggle} onOpenLayers={() => setLayersOpen(true)} />
        {hasPanel && <Slot name={MAP_SLOTS.panel} />}
      </main>
    </MapProvider>
  )
}
