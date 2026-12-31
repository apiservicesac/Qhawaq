import Skeleton from '@/components/skeleton'

export function AppLoading() {
  return (
    <div role="status" aria-busy className="grid h-dvh bg-background shell:grid-cols-[var(--spacing-rail)_minmax(0,1fr)]">
      <span className="border-r border-edge bg-card max-shell:hidden" />
      <div className="flex min-w-0 flex-col">
        <span className="h-topbar bg-card" />
        <div className="flex-1 p-4 shell:p-6">
          <Skeleton className="h-full w-full rounded-lg" />
        </div>
      </div>
    </div>
  )
}
