import { useTimelineLabel } from '../hooks/use_timeline_label'
import DayPicker from './day_picker'
import TimelineTrack from './timeline_track'

export default function TimelineBar() {
  const label = useTimelineLabel()
  return (
    <div className="grid shrink-0 grid-cols-[auto_minmax(0,1fr)] items-center gap-x-4 border-t border-edge bg-card px-4 pb-4 pt-3 shell:h-timeline shell:grid-cols-[auto_auto_minmax(0,1fr)] shell:gap-x-4.5 shell:rounded-b-lg shell:px-5 shell:py-0">
      <DayPicker />
      <div className="contents max-shell:grid max-shell:gap-3.5">
        <p aria-live="polite" className="text-ui-small font-semibold leading-tight shell:w-31">{label}</p>
        <TimelineTrack label={label} />
      </div>
    </div>
  )
}
