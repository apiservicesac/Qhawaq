import { useTimeline } from '@/modules/map'
import { useSelectedKind } from '../hooks/use_selected_kind'
import HazardAreas from './hazard_areas'

export default function SelectedHazard() {
  const kind = useSelectedKind()
  const { current, hasData } = useTimeline()
  return kind && hasData ? <HazardAreas kind={kind} day={current.day} /> : null
}
