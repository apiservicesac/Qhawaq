import { cn } from '@/lib/utils'
import { BAND_HEXAGONS } from './band_hexagons_layout'

export default function BandHexagons({ className }: { className?: string }) {
  return (
    <svg viewBox="0 0 390 136" aria-hidden className={cn('absolute right-0 top-0 h-full', className)}>
      {BAND_HEXAGONS.map(([column, row, color]) => (
        <path key={`${column}-${row}`} className={color}
          d={`M${30 + column * 48 + (row % 2) * 24} ${20 + row * 42 - 28}l24 14v28l-24 14-24-14v-28z`} />
      ))}
    </svg>
  )
}
