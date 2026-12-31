import type * as React from 'react'
import { useState } from 'react'
import { ChevronDownIcon } from 'lucide-react'
import FloatingPanel from '@/components/floating_panel'

export default function FilterButton({ label, value, icon: Icon, children }: {
  label: string; value: string; icon: React.ElementType; children: (close: () => void) => React.ReactNode
}) {
  const [open, setOpen] = useState(false)
  const close = () => setOpen(false)
  return (
    <div className="relative min-w-0 flex-1">
      <button type="button" aria-label={`${label}: ${value}`} aria-haspopup="dialog" aria-expanded={open} onClick={() => setOpen(true)}
        className="flex h-field w-full items-center gap-3 rounded-md border-[1.5px] border-input bg-card px-3 text-left text-ui-small hover:bg-accent">
        <Icon className="size-icon shrink-0 text-muted-foreground" strokeWidth={1.8} aria-hidden />
        <span className="min-w-0 flex-1 truncate">{value}</span>
        <ChevronDownIcon className="size-icon-sm shrink-0 text-muted-foreground" strokeWidth={2.2} aria-hidden />
      </button>
      {open && <FloatingPanel label={label} onClose={close} className="shell:left-0 shell:top-full shell:mt-1.5 shell:w-96">{children(close)}</FloatingPanel>}
    </div>
  )
}
