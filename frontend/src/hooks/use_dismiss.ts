import { useEffect, type RefObject } from 'react'

// Closes something that floats when people press Escape or touch elsewhere.
export function useDismiss(container: RefObject<HTMLElement | null>, open: boolean, onDismiss: () => void) {
  useEffect(() => {
    if (!open) return
    const onKey = (event: KeyboardEvent) => { if (event.key === 'Escape') onDismiss() }
    const onPointer = (event: PointerEvent) => {
      if (!container.current?.contains(event.target as Node)) onDismiss()
    }
    document.addEventListener('keydown', onKey)
    document.addEventListener('pointerdown', onPointer)
    return () => {
      document.removeEventListener('keydown', onKey)
      document.removeEventListener('pointerdown', onPointer)
    }
  }, [container, open, onDismiss])
}
