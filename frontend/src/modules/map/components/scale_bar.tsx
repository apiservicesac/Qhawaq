import { useFormat } from '@/hooks/use_format'
import { useMapScale } from '../hooks/use_map_scale'

export default function ScaleBar() {
  const format = useFormat()
  const scale = useMapScale()
  if (!scale) return null
  return (
    <span className="grid justify-items-center gap-0.5 text-foreground">
      <span aria-hidden className="h-1.5 border-[1.5px] border-t-0 border-foreground" style={{ width: scale.pixels }} />
      <span className="leading-none">{format.distance(scale.meters)}</span>
    </span>
  )
}
