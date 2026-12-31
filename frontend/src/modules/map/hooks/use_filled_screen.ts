import { useEffect, useState } from 'react'

// Some phones cannot use the whole screen; there the map fills the page.
export function useFilledScreen() {
  const [isFilled, setFilled] = useState(false)
  useEffect(() => {
    const onChange = () => { if (!document.fullscreenElement) setFilled(false) }
    document.addEventListener('fullscreenchange', onChange)
    return () => document.removeEventListener('fullscreenchange', onChange)
  }, [])
  const toggle = () => {
    setFilled(!isFilled)
    if (!isFilled) document.documentElement.requestFullscreen?.().catch(() => undefined)
    else if (document.fullscreenElement) void document.exitFullscreen()
  }
  return { isFilled, toggle }
}
