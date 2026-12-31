import { useTranslation } from 'react-i18next'
import { Slot } from '@/core'
import { useMapState } from '../hooks/use_map_state'
import { HAZARD_LAYERS, MAP_SLOTS } from '../lib/constants'

export default function SourceNote() {
  const { t } = useTranslation('map')
  const { layer } = useMapState()
  const isHazard = HAZARD_LAYERS.some(hazard => hazard === layer)
  return (
    <p className="absolute bottom-4 left-4 z-10 max-w-[calc(100%-6rem)] rounded-md border border-border bg-card px-3 py-1.5 text-ui-note text-muted-foreground not-has-[span>span]:hidden max-shell:hidden">
      <span className="[&>span+span]:before:content-[',_']"><Slot name={MAP_SLOTS.source} /></span>
      {isHazard && `. ${t('not_official')}`}
      {layer === 'temperature' && `. ${t('adjusted_by_altitude')}`}
    </p>
  )
}
