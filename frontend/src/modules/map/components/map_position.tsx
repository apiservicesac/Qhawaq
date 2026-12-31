import CursorPoint from './cursor_point'
import ScaleBar from './scale_bar'

export default function MapPosition() {
  return (
    <div className="pointer-events-none absolute bottom-4 right-4 z-10 flex min-h-9.5 items-center gap-4.5 rounded-md border border-border bg-card px-3 py-1.5 text-ui-note tabular-nums text-muted-foreground max-shell:hidden">
      <CursorPoint />
      <ScaleBar />
    </div>
  )
}
