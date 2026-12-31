import { useEffect, useState } from 'react'
import { Layer, Source, useMap, type SourceProps } from '@vis.gl/react-maplibre'
import type { CanvasSource } from 'maplibre-gl'
import { AREAS_ANCHOR, useOutline } from '@/modules/map'
import { useAltitudes } from '../api/use_altitudes'
import { useForecastField } from '../api/use_forecast_field'
import { createFieldCanvas, FIELD_CORNERS, paintField } from '../lib/field_canvas'
import { nearestTime } from '../lib/field_grid'
import { createPointReader } from '../lib/field_values'
import type { ForecastField, Painted } from '../types/weather.types'

const SOURCE = 'weather_field'

// MapLibre takes a canvas as a source, which the types of its React wrapper leave out.
const canvasSource = (canvas: HTMLCanvasElement) =>
  ({ type: 'canvas', canvas, coordinates: FIELD_CORNERS, animate: false }) as unknown as SourceProps

export default function FieldImage({ field, painted, moment }: { field: ForecastField; painted: Painted; moment: Date }) {
  const { current: map } = useMap()
  const [canvas] = useState(createFieldCanvas)
  const { data } = useForecastField(field)
  const outline = useOutline().data
  const needsAltitudes = painted === 'temperature'
  const altitudes = useAltitudes(needsAltitudes).data ?? null
  const step = data ? nearestTime(data.times, moment) : null

  useEffect(() => {
    if (!data || !outline || step === null || (needsAltitudes && !altitudes)) return
    paintField(canvas, { outline, altitudes, painted, read: createPointReader(data, painted, step) })
    const source = map?.getSource<CanvasSource>(SOURCE)
    source?.play()
    source?.pause()
  }, [map, canvas, data, outline, altitudes, needsAltitudes, painted, step])

  return (
    <Source id={SOURCE} {...canvasSource(canvas)}>
      <Layer id={SOURCE} type="raster" beforeId={AREAS_ANCHOR} paint={{ 'raster-fade-duration': 0 }} />
    </Source>
  )
}
