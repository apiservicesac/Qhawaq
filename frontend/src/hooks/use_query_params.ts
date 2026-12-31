import { useSearchParams } from 'react-router-dom'

export type QueryPatch = Record<string, string | number | null>

export function useQueryParams() {
  const [params, setParams] = useSearchParams()
  // From the address itself: with two quick changes, the second would undo the first if it came from what is drawn.
  const update = (patch: QueryPatch | ((current: URLSearchParams) => QueryPatch)) => {
    const next = new URLSearchParams(window.location.search)
    const changes = typeof patch === 'function' ? patch(next) : patch
    for (const [name, value] of Object.entries(changes)) {
      if (value === null || value === '') next.delete(name)
      else next.set(name, String(value))
    }
    setParams(next, { replace: true, preventScrollReset: true })
  }
  return [params, update] as const
}
