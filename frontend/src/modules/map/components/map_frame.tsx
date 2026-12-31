import { useTranslation } from 'react-i18next'
import { Slot } from '@/core'
import { useMapState } from '../hooks/use_map_state'
import { MAP_SLOTS } from '../lib/constants'
import { touchesMark } from '../lib/marks'
import FocusPoint from './focus_point'
import LayersButton from './layers_button'
import MapCanvas from './map_canvas'
import MapControls from './map_controls'
import SourceNote from './source_note'
import TimelineBar from './timeline_bar'

export default function MapFrame({ onOpenLayers }: { onOpenLayers: () => void }) {
  const { t } = useTranslation('map')
  const { point, panel, choosePoint } = useMapState()
  return (
    <section aria-label={t('map')} className="@container relative flex min-h-0 min-w-0 flex-col shell:rounded-lg shell:border shell:border-border shell:bg-card">
      <div className="relative min-h-0 flex-1 overflow-hidden bg-sea shell:rounded-t-lg">
        <MapCanvas id="main" center={point} cursor={panel === 'zone' ? 'crosshair' : 'pointer'}
          onClick={event => { if (panel !== 'zone' && !touchesMark(event)) choosePoint({ latitude: event.lngLat.lat, longitude: event.lngLat.lng }) }}>
          <FocusPoint />
          <Slot name={MAP_SLOTS.layers} />
          <MapControls />
        </MapCanvas>
        <div className="pointer-events-none absolute inset-x-4 top-4 z-10 shell:right-20"><Slot name={MAP_SLOTS.legend} /></div>
        <LayersButton onOpen={onOpenLayers} />
        <SourceNote />
      </div>
      {panel !== 'earthquakes' && <TimelineBar />}
    </section>
  )
}
