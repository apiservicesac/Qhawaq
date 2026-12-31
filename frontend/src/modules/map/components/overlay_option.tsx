import { useTranslation } from 'react-i18next'
import Switch from '@/components/switch'
import { useMapState } from '../hooks/use_map_state'
import type { OVERLAYS } from '../lib/constants'

export default function OverlayOption({ overlay }: { overlay: typeof OVERLAYS[number] }) {
  const { t } = useTranslation('map')
  const { overlays, showOverlay, openPanel } = useMapState()
  const { id, icon: Icon, panel } = overlay
  const name = t(`overlays.${id}`)
  return (
    <div className="flex min-h-10.5 items-center gap-3 text-ui-small font-medium">
      <Icon className="size-icon shrink-0 text-primary" strokeWidth={1.8} aria-hidden />
      {panel
        ? (
          <button type="button" onClick={() => openPanel(panel)} title={t('open_filters')}
            className="min-w-0 flex-1 text-left underline decoration-input underline-offset-4 hover:text-primary">
            {name}
          </button>
        )
        : <span className="min-w-0 flex-1">{name}</span>}
      <Switch label={name} checked={overlays.includes(id)} onChange={shown => showOverlay(id, shown)} />
    </div>
  )
}
