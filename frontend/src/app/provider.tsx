import type * as React from 'react'
import { QueryClientProvider } from '@tanstack/react-query'
import { Toaster } from '@/components/toaster'
import { queryClient } from './query_client'

export function AppProvider({ children }: { children: React.ReactNode }) {
  return (
    <QueryClientProvider client={queryClient}>
      {children}
      <Toaster />
    </QueryClientProvider>
  )
}
