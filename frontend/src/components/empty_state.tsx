import type * as React from 'react'

export default function EmptyState({ icon: Icon, title, description, action }: {
  icon: React.ElementType; title: string; description?: string; action?: React.ReactNode
}) {
  return (
    <div className="flex flex-col items-center gap-2 px-6 py-12 text-center">
      <span className="mb-1.5 grid size-15 place-items-center rounded-tile bg-band text-primary">
        <Icon className="size-7.5" strokeWidth={1.5} aria-hidden />
      </span>
      <p className="text-ui-heading font-semibold tracking-tight">{title}</p>
      {description && <p className="max-w-115 text-ui-small text-muted-foreground">{description}</p>}
      {action && <div className="pt-3">{action}</div>}
    </div>
  )
}
