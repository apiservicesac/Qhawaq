import { useMemo } from 'react'
import { Layer, Source } from '@vis.gl/react-maplibre'
import { AREAS_ANCHOR } from '@/modules/map'
import { useForecastField } from '../api/use_forecast_field'
import { nearestTime } from '../lib/field_grid'
import { windLines } from '../lib/wind_lines'
import { windShapes } from '../lib/wind_shapes'

export default function WindLines({ moment }: { moment: Date }) {
  const { data } = useForecastField('wind')
  const step = data ? nearestTime(data.times, moment) : null
  const shapes = useMemo(() => windShapes(data && step !== null ? windLines(data, step) : []), [data, step])
  return (
    <Source id="wind_lines" type="geojson" data={shapes}>
      <Layer id="wind_lines" type="line" beforeId={AREAS_ANCHOR}
        paint={{ 'line-color': '#FFFFFF', 'line-width': 1.4, 'line-opacity': ['get', 'strength'] }} />
    </Source>
  )
}
