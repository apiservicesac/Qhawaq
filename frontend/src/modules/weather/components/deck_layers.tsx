import type { LayersList } from '@deck.gl/core'
import { MapLibreOverlay } from '@deck.gl/maplibre'
import { useControl } from '@vis.gl/react-maplibre'

export default function DeckLayers({ layers }: { layers: LayersList }) {
  const overlay = useControl(() => new MapLibreOverlay({ interleaved: true, layers: [] }))
  overlay.setProps({ layers })
  return null
}
