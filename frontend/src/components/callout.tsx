import type * as React from 'react'
import { TriangleAlertIcon } from 'lucide-react'
import { cn } from '@/lib/utils'

export default function Callout({ title, className, children }: {
  title: string; className?: string; children?: React.ReactNode
}) {
  return (
    <div role="status" className={cn('flex gap-2.5 rounded-lg border border-warning-edge bg-warning-soft px-3.5 py-2.5 text-ui-meta text-warning-ink', className)}>
      <TriangleAlertIcon className="size-icon shrink-0" strokeWidth={1.8} aria-hidden />
      <div className="min-w-0">
        <p className="font-semibold">{title}</p>
        {children}
      </div>
    </div>
  )
}
