import { useState } from 'react'
import { useTranslation } from 'react-i18next'
import { SlidersHorizontalIcon } from 'lucide-react'
import { Slot } from '@/core'
import { cn } from '@/lib/utils'
import { MAP_SLOTS } from '../lib/constants'
import GroundControls from './ground_controls'
import GroundPanel from './ground_panel'
import MapControl from './map_control'
import ScreenControls from './screen_controls'
import ToolGroup from './tool_group'
import ViewControls from './view_controls'
import ZoomControls from './zoom_controls'

// On a phone the tools wait behind one button, to leave the map in sight.
export default function MapControls({ isFilled, onFill }: { isFilled: boolean; onFill: () => void }) {
  const { t } = useTranslation('map')
  const [toolsOpen, setToolsOpen] = useState(false)
  const [groundOpen, setGroundOpen] = useState(false)
  return (
    <>
      <div role="toolbar" aria-label={t('tools')} onClick={() => setToolsOpen(false)}
        className={cn('absolute bottom-18 right-4 z-10 grid grid-cols-2 items-start gap-2.5 shell:bottom-18 shell:top-4 shell:flex shell:flex-col shell:flex-wrap-reverse shell:content-start',
          !toolsOpen && 'max-shell:hidden')}>
        <ZoomControls />
        <ViewControls />
        <GroundControls onOpenGround={() => setGroundOpen(true)} />
        <ToolGroup className="empty:hidden"><Slot name={MAP_SLOTS.controls} /></ToolGroup>
        <ScreenControls isFilled={isFilled} onFill={onFill} />
      </div>
      <ToolGroup className="absolute bottom-4 right-4 z-10 shell:hidden">
        <MapControl icon={SlidersHorizontalIcon} label={t('tools')} pressed={toolsOpen} aria-expanded={toolsOpen} onClick={() => setToolsOpen(!toolsOpen)} />
      </ToolGroup>
      {groundOpen && <GroundPanel onClose={() => setGroundOpen(false)} />}
    </>
  )
}
