import { Marker } from '@vis.gl/react-maplibre'
import { HazardAreas, type HazardKind } from '@/modules/hazards'
import { MapCanvas, type MapPoint } from '@/modules/map'
import PointPin from './point_pin'

export default function DayMap({ point, kind, day }: { point: MapPoint; kind: HazardKind | null; day: string }) {
  return (
    <div className="relative h-47.5 bg-sea">
      <MapCanvas center={point} interactive={false}>
        {kind && <HazardAreas kind={kind} day={day} />}
        <Marker {...point} anchor="bottom"><PointPin /></Marker>
      </MapCanvas>
    </div>
  )
}
