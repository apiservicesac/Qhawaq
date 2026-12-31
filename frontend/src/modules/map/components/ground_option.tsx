import { useTranslation } from 'react-i18next'
import { useMapState } from '../hooks/use_map_state'
import type { Ground } from '../types/map.types'

export default function GroundOption({ ground }: { ground: Ground }) {
  const { t } = useTranslation('map')
  const { ground: shown, showGround } = useMapState()
  return (
    <label className="group relative block text-ui-note font-medium leading-tight text-subtle-foreground has-checked:font-semibold has-checked:text-primary">
      <input type="radio" name="ground" value={ground} checked={ground === shown} onChange={() => showGround(ground)} className="absolute inset-0 z-10 size-full cursor-pointer opacity-0" />
      <img src={`/map/ground_${ground}.jpg`} alt="" width={240} height={160}
        className="mb-1.5 h-15 w-full rounded-md object-cover outline outline-border group-hover:outline-2 group-hover:outline-input group-has-checked:outline-3 group-has-checked:outline-offset-2 group-has-checked:outline-primary group-has-focus-visible:outline-focus" />
      {t(`grounds.${ground}`)}
    </label>
  )
}
