import { Layer, Source } from '@vis.gl/react-maplibre'
import { MARK, useMapState, useMarkClick } from '@/modules/map'
import { useEarthquakes } from '../api/use_earthquakes'
import { MARKS_LAYER } from '../lib/constants'
import { earthquakePoints } from '../lib/earthquake_points'
import { useFiltersStore } from '../stores/filters_store'
import EarthquakePopup from './earthquake_popup'

export default function EarthquakeMarks() {
  const { overlays } = useMapState()
  const { data: earthquakes = [] } = useEarthquakes()
  const chosen = useFiltersStore(state => state.chosen)
  const choose = useFiltersStore(state => state.choose)
  useMarkClick(MARKS_LAYER, ({ code }) => choose(String(code)))
  if (!overlays.includes('earthquakes')) return null
  const opened = earthquakes.find(({ code }) => code === chosen)
  return (
    <>
      <Source id="earthquakes" type="geojson" data={earthquakePoints(earthquakes)}>
        <Layer id={MARKS_LAYER} type="circle" metadata={MARK} layout={{ 'circle-sort-key': ['get', 'magnitude'] }}
          paint={{
            'circle-radius': ['interpolate', ['linear'], ['get', 'magnitude'], 2, 3, 4, 5, 5, 10, 6, 17],
            'circle-color': '#FFFFFF', 'circle-opacity': 0.8, 'circle-stroke-color': '#151D28', 'circle-stroke-width': 1.6,
          }} />
      </Source>
      {opened && <EarthquakePopup earthquake={opened} onClose={() => choose(null)} />}
    </>
  )
}
