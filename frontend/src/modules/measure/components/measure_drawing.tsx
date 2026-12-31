import { Layer, Source } from '@vis.gl/react-maplibre'
import { useMeasureClicks } from '../hooks/use_measure_clicks'
import { measureShape } from '../lib/measure_shape'
import { useMeasureStore } from '../stores/measure_store'

const COLOR = '#C2185B'

export default function MeasureDrawing() {
  const { points, mode } = useMeasureStore()
  useMeasureClicks()
  return (
    <Source id="measure" type="geojson" data={measureShape(points, mode)}>
      <Layer id="measure_area" type="fill" filter={['==', ['geometry-type'], 'Polygon']} paint={{ 'fill-color': COLOR, 'fill-opacity': 0.18 }} />
      <Layer id="measure_line" type="line" filter={['==', ['geometry-type'], 'LineString']} paint={{ 'line-color': COLOR, 'line-width': 3 }} />
      <Layer id="measure_points" type="circle" filter={['==', ['geometry-type'], 'Point']}
        paint={{ 'circle-radius': 5.5, 'circle-color': '#FFFFFF', 'circle-stroke-color': COLOR, 'circle-stroke-width': 3 }} />
    </Source>
  )
}
