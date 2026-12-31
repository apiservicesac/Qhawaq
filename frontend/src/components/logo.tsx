export default function Logo({ className }: { className?: string }) {
  return (
    <svg viewBox="0 0 64 64" aria-hidden className={className}>
      <path d="M4.200 37.500A26 26 0 1 1 55.700 34.500L41.500 21.500 34 30 25 17z" className="fill-hexagon-bright" />
      <path d="M6.200 43L25 23.500l9 13 7.800-8.500L62 60H30A26 26 0 0 1 6.200 43z" className="fill-primary dark:fill-foreground" />
    </svg>
  )
}
