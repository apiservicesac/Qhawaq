import { useTranslation } from 'react-i18next'
import { Slot } from '@/core'
import { cn } from '@/lib/utils'
import { useMapState } from '../hooks/use_map_state'
import { HAZARD_LAYERS, MAP_SLOTS, SOURCE_NOTE } from '../lib/constants'
import GroundCredits from './ground_credits'

// The satellite and the streets ask to be credited on every screen, so a phone shows the note only with them.
export default function SourceNote() {
  const { t } = useTranslation('map')
  const { layer, ground } = useMapState()
  const isHazard = HAZARD_LAYERS.some(hazard => hazard === layer)
  return (
    <p className={cn('absolute bottom-18 left-4 z-10 max-w-[calc(100%-9.5rem)] rounded-md border border-border bg-card px-3 py-1.5 text-ui-note text-muted-foreground not-has-[span>span]:hidden shell:bottom-4 shell:max-w-[calc(100%-21rem)]',
      ground === 'relief' && 'max-shell:hidden')}>
      <span id={SOURCE_NOTE} className="[&>span+span]:before:content-[',_']">
        <Slot name={MAP_SLOTS.source} />
        {ground !== 'relief' && <GroundCredits ground={ground} />}
      </span>
      {isHazard && `. ${t('not_official')}`}
      {layer === 'temperature' && `. ${t('adjusted_by_altitude')}`}
    </p>
  )
}
