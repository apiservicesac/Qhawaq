import type { Position } from 'geojson'
import type { FieldData } from '../types/weather.types'
import { WIND_LINES } from './constants'
import { createSampler } from './field_grid'

const { spacing, steps, stride, least, fade } = WIND_LINES

export interface WindLine {
  path:      Position[]
  // From 0, invisible, to 1, for each point of the path.
  strengths: number[]
}

// Every other row is shifted, so the lines do not form columns.
function startingPoints({ north, west, step_degrees, rows, columns }: FieldData): Position[] {
  const [height, width] = [rows * step_degrees, columns * step_degrees]
  return Array.from({ length: Math.floor(height / spacing) }, (_, row) =>
    Array.from({ length: Math.floor(width / spacing) }, (_unused, column) => [
      west + (column + (row % 2) / 2) * spacing, north - row * spacing,
    ])).flat()
}

// From 0 on the edge of the forecast to 1 well inside it.
function strengthAt([longitude, latitude]: Position, { north, west, step_degrees, rows, columns }: FieldData): number {
  const [east, south] = [west + (columns - 1) * step_degrees, north - (rows - 1) * step_degrees]
  const toEdge = Math.min(longitude - west, east - longitude, north - latitude, latitude - south)
  return Math.min(1, Math.max(0, toEdge / fade))
}

// Lines that follow the wind from points spread over the map. Each grows stronger toward where the wind goes.
export function windLines(data: FieldData, step: number): WindLine[] {
  const sample = createSampler(data)
  const [east, north] = [data.values.east_meters_per_second[step], data.values.north_meters_per_second[step]]
  const follow = (start: Position): Position[] => {
    const path = [start]
    for (let count = 0; count < steps; count += 1) {
      const [longitude, latitude] = path[path.length - 1]
      const [toEast, toNorth] = [sample(east, latitude, longitude), sample(north, latitude, longitude)]
      if (toEast === null || toNorth === null || Math.hypot(toEast, toNorth) < least) break
      path.push([longitude + toEast * stride, latitude + toNorth * stride])
    }
    return path
  }
  return startingPoints(data).map(follow).filter(path => path.length > 2).map(path => ({
    path,
    strengths: path.map((point, index) => (0.2 + (0.8 * index) / (path.length - 1)) * strengthAt(point, data)),
  }))
}
