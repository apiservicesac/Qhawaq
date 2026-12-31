import { useMapState } from '@/modules/map'
import MeasureDrawing from './measure_drawing'

export default function MeasureLayer() {
  const { panel } = useMapState()
  return panel === 'measure' ? <MeasureDrawing /> : null
}
