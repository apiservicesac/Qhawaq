import { createBrowserRouter, Navigate } from 'react-router-dom'
import { AppLoading } from '@/app/routes/app_loading'
import { RouteError } from '@/app/routes/route_error'
import { routerRegistry } from '@/core'
import { AppLayout } from '@/modules/shell'
import { lazyPage } from './lazy_page'

export function buildRouter() {
  return createBrowserRouter([
    {
      element:                <AppLayout />,
      errorElement:           <RouteError />,
      hydrateFallbackElement: <AppLoading />,
      children: [
        ...routerRegistry.all().map(route => ({
          path: route.path, lazy: lazyPage(route.page), errorElement: <RouteError />,
        })),
        { path: '*', element: <Navigate to="/" replace /> },
      ],
    },
  ])
}
