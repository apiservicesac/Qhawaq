import { useState } from 'react'
import { Layer, Source } from '@vis.gl/react-maplibre'
import { MARK, useMapState, useMarkClick } from '@/modules/map'
import { useNaturalEvents } from '../api/use_natural_events'
import { EVENTS_LAYER } from '../lib/constants'
import { eventPoints } from '../lib/event_points'
import NaturalEventPopup from './natural_event_popup'

export default function NaturalEvents() {
  const { overlays } = useMapState()
  const { data: events = [] } = useNaturalEvents()
  const [chosen, setChosen] = useState<string | null>(null)
  useMarkClick(EVENTS_LAYER, ({ code }) => setChosen(String(code)))
  if (!overlays.includes('natural_events')) return null
  const opened = events.find(({ code }) => code === chosen)
  return (
    <>
      <Source id="natural_events" type="geojson" data={eventPoints(events)}>
        <Layer id={EVENTS_LAYER} type="circle" metadata={MARK}
          paint={{ 'circle-radius': 8, 'circle-color': '#1F4F8A', 'circle-stroke-color': '#FFFFFF', 'circle-stroke-width': 2.5 }} />
      </Source>
      {opened && <NaturalEventPopup event={opened} onClose={() => setChosen(null)} />}
    </>
  )
}
