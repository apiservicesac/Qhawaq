import type { Painted } from '../types/weather.types'

type Stop = [value: number, red: number, green: number, blue: number]

interface Ramp {
  stops:  Stop[]
  alpha:  number
  labels: [number, number, number]
  unit:   string
}

export const RAMPS: Record<Painted, Ramp> = {
  temperature: {
    stops: [[-10, 96, 78, 168], [0, 74, 134, 200], [8, 98, 186, 196], [15, 168, 212, 150], [21, 247, 224, 122], [27, 240, 152, 72], [34, 196, 52, 52]],
    alpha: 175, labels: [-10, 12, 34], unit: '°C',
  },
  precipitation: {
    stops: [[0, 190, 225, 240], [2, 120, 185, 225], [8, 45, 115, 195], [18, 60, 50, 150], [35, 150, 30, 130]],
    alpha: 215, labels: [0, 17, 35], unit: 'mm',
  },
  day_rain: {
    stops: [[0, 238, 243, 236], [8, 176, 219, 214], [25, 88, 168, 200], [50, 42, 98, 170], [100, 74, 38, 130]],
    alpha: 205, labels: [0, 50, 100], unit: 'mm',
  },
  wind: {
    stops: [[0, 238, 240, 230], [8, 170, 214, 190], [18, 80, 170, 165], [30, 35, 100, 135], [50, 80, 30, 100]],
    alpha: 170, labels: [0, 25, 50], unit: 'km/h',
  },
  rain_week: {
    stops: [[0, 238, 243, 236], [20, 176, 219, 214], [60, 88, 168, 200], [120, 42, 98, 170], [200, 74, 38, 130]],
    alpha: 205, labels: [0, 100, 200], unit: 'mm',
  },
}
// Rain in three hours fades in: below the first it is not drawn, and each millimeter adds to it.
export const RAIN_FADE = { least: 0.2, base: 60, perMillimeter: 22 }

export const KILOMETERS_PER_HOUR = 3.6
export const DEGREES_PER_METER = 0.0065

// The field is painted over the terrain tiles of zoom 6 that cover Peru.
export const FIELD_TILES = { zoom: 6, left: 17, top: 32, columns: 3, rows: 4, pixels: 256 }

export const WIND_LINES = { spacing: 0.6, steps: 16, stride: 0.012, least: 0.4, fade: 1.5 }
