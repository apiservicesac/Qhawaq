import { cn } from '@/lib/utils'

export interface SegmentOption<Value extends string> {
  value: Value
  label: string
}

export default function SegmentedControl<Value extends string>({ label, value, options, onChange, className }: {
  label: string; value: Value; options: SegmentOption<Value>[]; onChange: (value: Value) => void; className?: string
}) {
  return (
    <div role="radiogroup" aria-label={label}
      className={cn('grid auto-cols-fr grid-flow-col gap-1 rounded-md border-[1.5px] border-border bg-card p-1', className)}>
      {options.map(option => (
        <label key={option.value}
          className="relative grid min-h-10 place-items-center rounded-sm px-1.5 text-ui-small font-medium text-subtle-foreground transition-colors hover:bg-accent has-checked:bg-primary has-checked:font-semibold has-checked:text-primary-foreground has-focus-visible:outline-3 has-focus-visible:outline-focus">
          <input type="radio" name={label} checked={value === option.value} onChange={() => onChange(option.value)}
            className="absolute inset-0 size-full opacity-0" />
          {option.label}
        </label>
      ))}
    </div>
  )
}
