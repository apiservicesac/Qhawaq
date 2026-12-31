import { RouterProvider } from 'react-router-dom'
import { AppProvider } from '@/app/provider'
import type { buildRouter } from '@/app/router'

export function App({ router }: { router: ReturnType<typeof buildRouter> }) {
  return (
    <AppProvider>
      <RouterProvider router={router} />
    </AppProvider>
  )
}
