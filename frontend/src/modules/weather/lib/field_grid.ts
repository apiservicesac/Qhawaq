import type { FieldData } from '../types/weather.types'

// Where a coordinate falls between two lines of the grid.
interface Between {
  before: number
  after:  number
  share:  number
}

export type Sampler = (values: number[], latitude: number, longitude: number) => number | null

function between(position: number, count: number): Between | null {
  if (position < 0 || position > count - 1) return null
  const before = Math.floor(position)
  return { before, after: Math.min(before + 1, count - 1), share: position - before }
}

// Reads the value at any point of a grid from the four around it.
export function createSampler({ north, west, step_degrees, rows, columns }: Pick<FieldData, 'north' | 'west' | 'step_degrees' | 'rows' | 'columns'>): Sampler {
  return (values, latitude, longitude) => {
    const row = between((north - latitude) / step_degrees, rows)
    const column = between((longitude - west) / step_degrees, columns)
    if (!row || !column) return null
    const along = (line: number) => {
      const first = values[line * columns + column.before]
      return first + (values[line * columns + column.after] - first) * column.share
    }
    return along(row.before) + (along(row.after) - along(row.before)) * row.share
  }
}

export function nearestTime(times: string[], moment: Date): number {
  const distances = times.map(time => Math.abs(new Date(time).getTime() - moment.getTime()))
  return distances.indexOf(Math.min(...distances))
}
