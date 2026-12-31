export default function DateField({ label, value, first, last, onChange }: {
  label: string; value: string; first?: string; last: string; onChange: (day: string) => void
}) {
  return (
    <label className="grid min-w-0 gap-1.5 text-ui-small font-medium">
      {label}
      <input type="date" required value={value} min={first} max={last} onChange={event => { if (event.target.value) onChange(event.target.value) }}
        className="h-field w-full min-w-0 rounded-md border-[1.5px] border-input bg-card px-3 font-normal" />
    </label>
  )
}
