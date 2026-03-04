import clsx from 'clsx'

export default function Skeleton({ className = '', count = 1 }: { className?: string; count?: number }) {
  return (
    <>
      {Array.from({ length: count }).map((_, i) => (
        <div
          key={i}
          className={clsx(
            'animate-pulse bg-s2 rounded-lg',
            className || 'h-4 w-full'
          )}
        />
      ))}
    </>
  )
}

export function CardSkeleton() {
  return (
    <div className="card space-y-3">
      <Skeleton className="h-3 w-1/3" />
      <Skeleton className="h-8 w-2/3" />
      <Skeleton className="h-3 w-1/4" />
    </div>
  )
}

export function ChartSkeleton() {
  return (
    <div className="card">
      <Skeleton className="h-4 w-1/4 mb-4" />
      <Skeleton className="h-48 w-full" />
    </div>
  )
}

export function TableSkeleton() {
  return (
    <div className="card space-y-2">
      <Skeleton className="h-4 w-1/3 mb-3" />
      <Skeleton className="h-8 w-full" count={5} />
    </div>
  )
}
