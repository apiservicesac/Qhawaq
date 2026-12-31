import { useSearchParams } from 'react-router-dom'

export type QueryPatch = Record<string, string | number | null>

export function useQueryParams() {
  const [params, setParams] = useSearchParams()
  const update = (patch: QueryPatch) => setParams(current => {
    const next = new URLSearchParams(current)
    for (const [name, value] of Object.entries(patch)) {
      if (value === null || value === '') next.delete(name)
      else next.set(name, String(value))
    }
    return next
  }, { replace: true, preventScrollReset: true })
  return [params, update] as const
}
