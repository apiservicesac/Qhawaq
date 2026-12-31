import type * as React from 'react'
import { cn } from '@/lib/utils'

interface IconButtonProps extends React.ComponentProps<'button'> {
  icon:  React.ElementType
  label: string
}

export default function IconButton({ icon: Icon, label, className, ...props }: IconButtonProps) {
  return (
    <button type="button" {...props} aria-label={label} title={label}
      className={cn('grid size-icon-button shrink-0 place-items-center rounded-md text-muted-foreground transition-colors hover:bg-accent hover:text-primary disabled:bg-transparent disabled:text-border', className)}>
      <Icon className="size-5.5" strokeWidth={1.8} aria-hidden />
    </button>
  )
}
