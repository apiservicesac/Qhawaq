import type { Color, Painted } from '../types/weather.types'
import { RAIN_FADE, RAMPS } from './constants'

function alphaOf(painted: Painted, value: number): number {
  if (painted !== 'precipitation') return RAMPS[painted].alpha
  if (value < RAIN_FADE.least) return 0
  return Math.min(RAMPS.precipitation.alpha, RAIN_FADE.base + RAIN_FADE.perMillimeter * value)
}

export function rampColor(painted: Painted, value: number): Color {
  const { stops } = RAMPS[painted]
  const position = stops.findIndex(([limit]) => limit >= value)
  const alpha = alphaOf(painted, value)
  if (position <= 0) {
    const [, red, green, blue] = position === 0 ? stops[0] : stops[stops.length - 1]
    return [red, green, blue, alpha]
  }
  const [lower, upper] = [stops[position - 1], stops[position]]
  const share = (value - lower[0]) / (upper[0] - lower[0])
  const blend = (channel: 1 | 2 | 3) => Math.round(lower[channel] + (upper[channel] - lower[channel]) * share)
  return [blend(1), blend(2), blend(3), alpha]
}

export function rampGradient(painted: Painted): string {
  const { stops } = RAMPS[painted]
  const [first, last] = [stops[0][0], stops[stops.length - 1][0]]
  const colors = stops.map(([value, red, green, blue]) => `rgb(${red}, ${green}, ${blue}) ${((value - first) / (last - first)) * 100}%`)
  return `linear-gradient(90deg, ${colors.join(', ')})`
}
