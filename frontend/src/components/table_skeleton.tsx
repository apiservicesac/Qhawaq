import Skeleton from './skeleton'

export default function TableSkeleton({ rows }: { rows: number }) {
  return (
    <div role="status" aria-busy className="divide-y divide-rule">
      {Array.from({ length: rows }, (_, index) => (
        <div key={index} className="flex h-15 items-center gap-3.5 px-5">
          <Skeleton className="size-9.5 rounded-md" />
          <Skeleton className="h-4 w-1/3" />
          <Skeleton className="ml-auto h-4 w-24" />
        </div>
      ))}
    </div>
  )
}
