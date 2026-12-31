import type * as React from 'react'
import { cn } from '@/lib/utils'

export default function IconTile({ icon: Icon, className }: { icon: React.ElementType; className?: string }) {
  return (
    <span className={cn('grid size-9.5 shrink-0 place-items-center rounded-md bg-band text-primary', className)}>
      <Icon className="size-icon" strokeWidth={1.8} aria-hidden />
    </span>
  )
}
