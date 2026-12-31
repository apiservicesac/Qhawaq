import type * as React from 'react'
import { cn } from '@/lib/utils'

export default function ToolGroup({ className, children }: { className?: string; children: React.ReactNode }) {
  return (
    <div className={cn('w-fit divide-y divide-rule overflow-hidden rounded-md border border-border bg-card shadow-overlay', className)}>
      {children}
    </div>
  )
}
