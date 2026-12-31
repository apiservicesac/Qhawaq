import { describe, expect, it } from 'vitest'
import type { FieldData } from '../types/weather.types'
import { windLines } from './wind_lines'

const grid = { north: 0, west: -80, step_degrees: 1, rows: 9, columns: 9 }
const windOf = (east: number, north: number) => ({
  ...grid, values: { east_meters_per_second: [Array(81).fill(east)], north_meters_per_second: [Array(81).fill(north)] },
}) as unknown as FieldData

describe('windLines', () => {
  it('follows the wind', () => {
    const lines = windLines(windOf(5, 0), 0)
    expect(lines.length).toBeGreaterThan(5)
    for (const { path } of lines) {
      expect(path[1][0]).toBeGreaterThan(path[0][0])
      expect(path[1][1]).toBe(path[0][1])
    }
  })

  it('grows stronger with the wind and fades on the edge', () => {
    const lines = windLines(windOf(1, 0), 0)
    const inside = lines.find(({ path }) => path[0][0] > -77 && path[0][0] < -75 && path[0][1] < -3 && path[0][1] > -5)
    expect(inside?.strengths[0]).toBeCloseTo(0.2)
    expect(inside?.strengths.at(-1)).toBeCloseTo(1)
    expect(lines.find(({ path }) => path[0][0] === -80)?.strengths[0]).toBe(0)
  })

  it('draws nothing when the air is still', () => {
    expect(windLines(windOf(0, 0), 0)).toEqual([])
  })
})
