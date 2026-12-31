import { Slot } from '@/core'
import { SHELL_SEARCH_SLOT } from '../lib/constants'

export default function Topbar() {
  return (
    <header className="flex h-topbar shrink-0 items-center justify-between gap-6 bg-card px-6 max-shell:hidden">
      <span className="text-ui-brand font-bold tracking-tight">Qhawaq</span>
      <div className="w-125"><Slot name={SHELL_SEARCH_SLOT} /></div>
    </header>
  )
}
