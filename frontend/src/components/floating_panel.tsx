import type * as React from 'react'
import { useRef } from 'react'
import { useDismiss } from '@/hooks/use_dismiss'
import { cn } from '@/lib/utils'

// Floats beside what opened it, and comes from below on a phone.
export default function FloatingPanel({ label, className, onClose, children }: {
  label: string; className?: string; onClose: () => void; children: React.ReactNode
}) {
  const container = useRef<HTMLDivElement>(null)
  useDismiss(container, true, onClose)
  return (
    <div ref={container} role="dialog" aria-label={label}
      className={cn('z-30 border border-border bg-card max-shell:fixed max-shell:inset-x-0 max-shell:bottom-0 max-shell:rounded-t-xl max-shell:px-5 max-shell:py-4 max-shell:shadow-sheet shell:absolute shell:w-86 shell:rounded-lg shell:px-3.5 shell:pb-3.5 shell:pt-3 shell:shadow-overlay', className)}>
      {children}
    </div>
  )
}
