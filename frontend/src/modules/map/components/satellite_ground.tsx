import { Layer, Source } from '@vis.gl/react-maplibre'
import { GROUND_ANCHOR, SATELLITE_TILES } from '../lib/constants'

export default function SatelliteGround() {
  return (
    <Source id="satellite" type="raster" tiles={[SATELLITE_TILES]} tileSize={256} maxzoom={14}>
      <Layer id="satellite" type="raster" beforeId={GROUND_ANCHOR} />
    </Source>
  )
}
