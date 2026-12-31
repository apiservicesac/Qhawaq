import type { LucideProps } from 'lucide-react'

export default function CompassIcon({ className }: LucideProps) {
  return (
    <svg viewBox="0 0 24 24" className={className} aria-hidden>
      <path d="M12 1l4.6 11H7.4z" className="fill-focus" />
      <path d="M12 23L7.4 12h9.2z" className="fill-input" />
    </svg>
  )
}
