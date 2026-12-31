import { useTranslation } from 'react-i18next'
import { Slot } from '@/core'
import { useMapState } from '../hooks/use_map_state'
import { thumbnailSlot } from '../lib/constants'
import type { BaseLayer } from '../types/map.types'

export default function BaseLayerOption({ layer }: { layer: BaseLayer }) {
  const { t } = useTranslation('map')
  const { layer: shown, showLayer } = useMapState()
  return (
    <label className="group relative block text-ui-note font-medium leading-tight text-subtle-foreground has-checked:font-semibold has-checked:text-primary shell:text-ui-meta">
      <input type="radio" name="layer" value={layer} checked={layer === shown} onChange={() => showLayer(layer)} className="absolute inset-0 z-10 size-full cursor-pointer opacity-0" />
      <span className="relative mb-1.5 block h-15 overflow-hidden rounded-md bg-sea outline outline-border group-hover:outline-2 group-hover:outline-input group-has-checked:outline-3 group-has-checked:outline-offset-2 group-has-checked:outline-primary group-has-focus-visible:outline-focus shell:h-19">
        <Slot name={thumbnailSlot(layer)} />
      </span>
      <span className="shell:hidden">{t(`short_names.${layer}`)}</span>
      <span className="max-shell:hidden">{t(`names.${layer}`)}</span>
    </label>
  )
}
