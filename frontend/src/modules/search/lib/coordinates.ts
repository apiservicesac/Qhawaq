import type { FoundPlace } from '../types/search.types'

const COORDINATES = /^\s*(-?\d+(?:\.\d+)?)\s*[,;\s]\s*(-?\d+(?:\.\d+)?)\s*$/

export function readCoordinates(text: string): FoundPlace | null {
  const match = COORDINATES.exec(text)
  if (!match) return null
  const [latitude, longitude] = [Number(match[1]), Number(match[2])]
  if (Math.abs(latitude) > 90 || Math.abs(longitude) > 180) return null
  return { code: '', name: `${latitude}, ${longitude}`, latitude, longitude }
}
