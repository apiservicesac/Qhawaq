import type * as React from 'react'
import { cn } from '@/lib/utils'

export default function LegendCard({ title, className, children }: { title: string; className?: string; children: React.ReactNode }) {
  return (
    <section aria-label={title} className={cn('pointer-events-auto rounded-md border border-border bg-card px-3.5 py-3 shadow-overlay shell:w-57.5', className)}>
      <p className="pb-2 text-ui-meta font-semibold">{title}</p>
      {children}
    </section>
  )
}
