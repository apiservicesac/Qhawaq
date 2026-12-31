import type { RouteDefinition } from './types'

export function createRouterRegistry() {
  const routes: RouteDefinition[] = []
  return {
    add: (added: RouteDefinition[]) => { routes.push(...added) },
    all: () => [...routes],
  }
}

export const routerRegistry = createRouterRegistry()
