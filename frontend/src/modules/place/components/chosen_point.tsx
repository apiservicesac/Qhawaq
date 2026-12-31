import { Marker } from '@vis.gl/react-maplibre'
import { useMapState } from '@/modules/map'
import PointPin from './point_pin'

export default function ChosenPoint() {
  const { point } = useMapState()
  return point ? <Marker {...point} anchor="bottom"><PointPin /></Marker> : null
}
