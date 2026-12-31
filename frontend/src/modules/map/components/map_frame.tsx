import { useTranslation } from 'react-i18next'
import { Slot } from '@/core'
import { cn } from '@/lib/utils'
import { useMapState } from '../hooks/use_map_state'
import { DRAWING_PANELS, MAP_SLOTS } from '../lib/constants'
import { touchesMark } from '../lib/marks'
import FocusPoint from './focus_point'
import LayersButton from './layers_button'
import MapCanvas from './map_canvas'
import MapControls from './map_controls'
import MapPosition from './map_position'
import ShownLimits from './shown_limits'
import SourceNote from './source_note'
import TimelineBar from './timeline_bar'

export default function MapFrame({ isFilled, onFill, onOpenLayers }: { isFilled: boolean; onFill: () => void; onOpenLayers: () => void }) {
  const { t } = useTranslation('map')
  const { point, panel, ground, isTilted, choosePoint } = useMapState()
  const isDrawing = panel !== null && DRAWING_PANELS.includes(panel)
  return (
    <section aria-label={t('map')} className={cn('@container relative flex min-h-0 min-w-0 flex-col shell:bg-card', !isFilled && 'shell:rounded-lg shell:border shell:border-border')}>
      <div className={cn('relative min-h-0 flex-1 overflow-hidden bg-sea', !isFilled && 'shell:rounded-t-lg')}>
        <MapCanvas id="main" center={point} ground={ground} isTilted={isTilted}
          cursor={isDrawing ? 'crosshair' : 'pointer'} doubleClickZoom={!isDrawing}
          onClick={event => { if (!isDrawing && !touchesMark(event)) choosePoint({ latitude: event.lngLat.lat, longitude: event.lngLat.lng }) }}>
          <FocusPoint />
          <ShownLimits />
          <Slot name={MAP_SLOTS.layers} />
          <MapControls isFilled={isFilled} onFill={onFill} />
          <MapPosition />
        </MapCanvas>
        <div className="pointer-events-none absolute inset-x-4 top-4 z-10 shell:right-20"><Slot name={MAP_SLOTS.legend} /></div>
        <Slot name={MAP_SLOTS.card} />
        <LayersButton onOpen={onOpenLayers} />
        <SourceNote />
      </div>
      {panel !== 'earthquakes' && <TimelineBar />}
    </section>
  )
}
