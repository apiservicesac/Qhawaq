import type { PlaceDay } from '../types/place.types'
import HistoryWeekDay from './history_week_day'

export default function HistoryWeek({ days, chosen, onChoose }: { days: PlaceDay[]; chosen: string; onChoose: (day: string) => void }) {
  return (
    <div className="relative grid flex-1 grid-cols-7 before:absolute before:inset-x-[7.14%] before:top-[47px] before:h-0.5 before:bg-border shell:before:top-[51px]">
      {days.map(day => <HistoryWeekDay key={day.day} day={day} isChosen={day.day === chosen} onChoose={() => onChoose(day.day)} />)}
    </div>
  )
}
