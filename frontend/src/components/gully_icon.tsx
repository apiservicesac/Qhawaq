import type * as React from 'react'

export default function GullyIcon(props: React.ComponentProps<'svg'>) {
  return (
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={1.8} strokeLinecap="round" strokeLinejoin="round" {...props}>
      <path d="M4 5l5 5-2 4 5 5M12 4l3 5-2 4 6 6" />
    </svg>
  )
}
