import type * as React from 'react'
import { cn } from '@/lib/utils'

export function DataTable({ children }: { children: React.ReactNode }) {
  return <table className="w-full border-collapse text-ui-small max-shell:block">{children}</table>
}

export function DataHead({ children }: { children: React.ReactNode }) {
  return (
    <thead className="max-shell:sr-only">
      <tr className="h-12 border-y border-edge bg-table-head text-left text-ui-meta text-primary">{children}</tr>
    </thead>
  )
}

export function DataBody({ children }: { children: React.ReactNode }) {
  return <tbody className="divide-y divide-rule max-shell:block">{children}</tbody>
}

// On a phone each row stacks its cells.
export function DataRow({ children }: { children: React.ReactNode }) {
  return <tr className="max-shell:grid max-shell:gap-1.5 max-shell:px-4 max-shell:py-3.5">{children}</tr>
}

export function HeadCell({ children }: { children: React.ReactNode }) {
  return <th scope="col" className="px-3 font-semibold first:pl-5 last:pr-5">{children}</th>
}

export function Cell({ className, ...props }: React.ComponentProps<'td'>) {
  return <td className={cn('shell:h-15 shell:px-3 shell:py-2 shell:first:pl-5 shell:last:pr-5', className)} {...props} />
}
