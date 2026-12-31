import type * as React from 'react'

// Beside the map; on a phone, a sheet over its lower part.
export default function SidePanel({ label, children }: { label: string; children: React.ReactNode }) {
  return (
    <aside aria-label={label}
      className="flex min-w-0 flex-col overflow-y-auto bg-card max-shell:fixed max-shell:inset-x-0 max-shell:bottom-0 max-shell:z-20 max-shell:max-h-[62dvh] max-shell:rounded-t-xl max-shell:px-4 max-shell:pb-4 max-shell:pt-5 max-shell:shadow-sheet shell:rounded-lg shell:border shell:border-border shell:px-5 shell:pb-4 shell:pt-4.5">
      {children}
    </aside>
  )
}
