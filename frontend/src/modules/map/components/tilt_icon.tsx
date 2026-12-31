import type { LucideProps } from 'lucide-react'

export default function TiltIcon({ className }: LucideProps) {
  return (
    <svg viewBox="0 0 24 24" className={className} fill="currentColor" aria-hidden>
      <text x="12" y="17.5" textAnchor="middle" fontSize="16" fontWeight="700">3D</text>
    </svg>
  )
}
