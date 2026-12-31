import Skeleton from '@/components/skeleton'
import TableSkeleton from '@/components/table_skeleton'

export default function PlaceSkeleton() {
  return (
    <div role="status" aria-busy>
      <div className="grid grid-cols-3 gap-4 py-4">
        {[0, 1, 2].map(column => <Skeleton key={column} className="h-14" />)}
      </div>
      <TableSkeleton rows={5} />
    </div>
  )
}
