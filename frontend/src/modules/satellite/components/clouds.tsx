import { Layer, Source } from '@vis.gl/react-maplibre'
import { today } from '@/lib/days'
import { IMAGES_ANCHOR, useMapState } from '@/modules/map'
import { cloudsAddress } from '../lib/clouds_address'
import { CLOUDS_ZOOM } from '../lib/constants'

export default function Clouds() {
  const { overlays, day } = useMapState()
  if (!overlays.includes('clouds')) return null
  return (
    <Source id="clouds" type="raster" tiles={[cloudsAddress(day, today())]} tileSize={256} maxzoom={CLOUDS_ZOOM}>
      <Layer id="clouds" type="raster" beforeId={IMAGES_ANCHOR} paint={{ 'raster-opacity': 0.5 }} />
    </Source>
  )
}
