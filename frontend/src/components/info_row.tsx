import type * as React from 'react'

// A fact in a list: what it is about, its name and detail, and its state at the end.
export default function InfoRow({ lead, title, detail, children }: {
  lead: React.ReactNode; title: string; detail: string; children?: React.ReactNode
}) {
  return (
    <div className="flex min-h-15 items-center gap-3 border-t border-rule py-2 text-ui-small">
      {lead}
      <div className="min-w-0 flex-1">
        <p className="truncate font-semibold">{title}</p>
        <p className="text-ui-meta text-muted-foreground">{detail}</p>
      </div>
      {children}
    </div>
  )
}
