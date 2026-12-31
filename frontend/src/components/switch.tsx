export default function Switch({ label, checked, onChange }: { label: string; checked: boolean; onChange: (checked: boolean) => void }) {
  return (
    <input type="checkbox" role="switch" aria-label={label} checked={checked} onChange={event => onChange(event.target.checked)}
      className="relative h-6.5 w-11 shrink-0 cursor-pointer appearance-none rounded-full bg-input transition-colors after:absolute after:left-0.75 after:top-0.75 after:size-5 after:rounded-full after:bg-card after:transition-transform checked:bg-primary checked:after:translate-x-4.5" />
  )
}
