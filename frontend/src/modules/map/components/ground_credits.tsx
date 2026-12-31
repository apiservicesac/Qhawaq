import type { Ground } from '../types/map.types'
import { GROUND_CREDITS } from '../lib/constants'

export default function GroundCredits({ ground }: { ground: Exclude<Ground, 'relief'> }) {
  return GROUND_CREDITS[ground].map(({ name, url }) => (
    <span key={name}><a href={url} target="_blank" rel="noreferrer" className="underline decoration-input underline-offset-2">{name}</a></span>
  ))
}
