import { useMemo } from 'react'
import { PathLayer } from '@deck.gl/layers'
import type { MapLibreLayerProps } from '@deck.gl/maplibre'
import { AREAS_ANCHOR } from '@/modules/map'
import { useForecastField } from '../api/use_forecast_field'
import { nearestTime } from '../lib/field_grid'
import { windLines, type WindLine } from '../lib/wind_lines'
import DeckLayers from './deck_layers'

export default function WindLines({ moment }: { moment: Date }) {
  const { data } = useForecastField('wind')
  const step = data ? nearestTime(data.times, moment) : null
  const lines = useMemo(() => data && step !== null ? windLines(data, step) : [], [data, step])
  return (
    <DeckLayers layers={[
      new PathLayer<WindLine, MapLibreLayerProps>({
        id: 'wind_lines', data: lines, getPath: ({ path }) => path as [number, number][], getColor: ({ colors }) => colors,
        getWidth: 1.4, widthUnits: 'pixels', capRounded: true, jointRounded: true, beforeId: AREAS_ANCHOR,
      }),
    ]} />
  )
}
