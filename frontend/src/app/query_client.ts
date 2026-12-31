import { QueryClient } from '@tanstack/react-query'
import { statusOf } from '@/lib/api'
import { MINUTE_MS } from '@/lib/constants'

function retryOnce(failures: number, error: Error): boolean {
  const status = statusOf(error)
  return failures < 1 && (status === null || status >= 500)
}

export const queryClient = new QueryClient({
  defaultOptions: { queries: { retry: retryOnce, staleTime: MINUTE_MS } },
})
