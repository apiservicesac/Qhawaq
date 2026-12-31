import type * as React from 'react'
import { cn } from '@/lib/utils'
import type { Tone } from '@/lib/tone'

const TONES: Record<Tone, string> = {
  neutral: 'bg-neutral text-subtle-foreground',
  info:    'bg-band text-selected-foreground',
  success: 'bg-success-light text-success',
  warning: 'bg-warning-light text-warning',
  danger:  'bg-danger-light text-danger',
}

export default function Badge({ tone = 'neutral', icon: Icon, children }: {
  tone?: Tone; icon?: React.ElementType; children: React.ReactNode
}) {
  return (
    <span className={cn('inline-flex items-center gap-1.5 whitespace-nowrap rounded-sm px-2.5 py-1 text-ui-meta font-semibold', TONES[tone])}>
      {Icon && <Icon className="size-icon-sm" strokeWidth={2.6} aria-hidden />}
      {children}
    </span>
  )
}
