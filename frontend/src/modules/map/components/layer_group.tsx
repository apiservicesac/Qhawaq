import type { BaseLayer } from '../types/map.types'
import BaseLayerOption from './base_layer_option'

export default function LayerGroup({ title, layers }: { title: string; layers: readonly BaseLayer[] }) {
  return (
    <fieldset>
      <legend className="pb-2.5 text-ui-lead font-semibold">{title}</legend>
      <div className="grid grid-cols-4 gap-x-2.5 gap-y-3 shell:grid-cols-2">
        {layers.map(layer => <BaseLayerOption key={layer} layer={layer} />)}
      </div>
    </fieldset>
  )
}
