import { useSyncExternalStore } from 'react'
import { PHONE_SCREEN } from '@/lib/constants'

function subscribe(onChange: () => void) {
  const screen = window.matchMedia(PHONE_SCREEN)
  screen.addEventListener('change', onChange)
  return () => screen.removeEventListener('change', onChange)
}

export function useIsPhone(): boolean {
  return useSyncExternalStore(subscribe, () => window.matchMedia(PHONE_SCREEN).matches)
}
