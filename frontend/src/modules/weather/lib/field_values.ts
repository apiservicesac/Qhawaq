import type { FieldData, Painted } from '../types/weather.types'
import { DEGREES_PER_METER } from './constants'
import { createSampler } from './field_grid'
import { kilometersPerHour } from './units'

export type PointReader = (latitude: number, longitude: number, altitude: number) => number | null

// The value to paint at a point. Temperature drops with the height the model does not see.
export function createPointReader(data: FieldData, painted: Painted, step: number): PointReader {
  const sample = createSampler(data)
  if (painted === 'wind') {
    const { east_meters_per_second: east, north_meters_per_second: north } = data.values
    return (latitude, longitude) => {
      const [toEast, toNorth] = [sample(east[step], latitude, longitude), sample(north[step], latitude, longitude)]
      return toEast === null || toNorth === null ? null : kilometersPerHour(Math.hypot(toEast, toNorth))
    }
  }
  if (painted === 'temperature') {
    return (latitude, longitude, altitude) => {
      const celsius = sample(data.values.celsius[step], latitude, longitude)
      const modelAltitude = sample(data.altitudes_meters, latitude, longitude)
      return celsius === null || modelAltitude === null ? null : celsius + (modelAltitude - altitude) * DEGREES_PER_METER
    }
  }
  return (latitude, longitude) => sample(data.values.millimeters[step], latitude, longitude)
}
