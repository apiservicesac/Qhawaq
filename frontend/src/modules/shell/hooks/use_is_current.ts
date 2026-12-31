import { useLocation } from 'react-router-dom'

export function useIsCurrent(within: readonly string[]): boolean {
  return within.includes(useLocation().pathname)
}
