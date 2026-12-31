import type { RouteDefinition } from '@/core'
import { RELOADED_KEY } from '@/lib/constants'

// A new version renames the page files: a tab opened before it reloads once to fetch the new names.
export function lazyPage(page: RouteDefinition['page']) {
  return async () => {
    try {
      const loaded = await page()
      sessionStorage.removeItem(RELOADED_KEY)
      return { Component: loaded.default }
    } catch (error) {
      if (sessionStorage.getItem(RELOADED_KEY)) throw error
      sessionStorage.setItem(RELOADED_KEY, 'yes')
      window.location.reload()
      return new Promise<never>(() => {})
    }
  }
}
