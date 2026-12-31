import { cn } from '@/lib/utils'

export default function Skeleton({ className }: { className?: string }) {
  return <span aria-hidden className={cn('block animate-pulse rounded-sm bg-band', className)} />
}
