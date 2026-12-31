import type * as React from 'react'
import IconButton from '@/components/icon_button'
import { cn } from '@/lib/utils'

export default function MapControl({ pressed, className, ...props }: React.ComponentProps<typeof IconButton> & { pressed?: boolean }) {
  return <IconButton aria-pressed={pressed} className={cn('rounded-none', pressed && 'bg-selected text-selected-foreground', className)} {...props} />
}
