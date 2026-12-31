import { Layer, Source } from '@vis.gl/react-maplibre'
import type { Theme } from '@/stores/theme_store'
import { GROUND_ANCHOR, STREETS_TILES } from '../lib/constants'
import { landColor, streetLayers, streetNames } from '../lib/streets_style'

export default function StreetsGround({ theme }: { theme: Theme }) {
  return (
    <>
      <Layer id="streets_land" type="background" beforeId={GROUND_ANCHOR} paint={{ 'background-color': landColor(theme) }} />
      <Source id="streets" type="vector" url={STREETS_TILES}>
        {streetLayers(theme).map(layer => <Layer key={layer.id} {...layer} beforeId={GROUND_ANCHOR} />)}
        {streetNames(theme).map(layer => <Layer key={layer.id} {...layer} />)}
      </Source>
    </>
  )
}
