import { expect, test } from 'vitest'
import { windShapes } from './wind_shapes'

test('puts together the parts with the same strength and leaves out the invisible ones', () => {
  const line = { path: [[0, 0], [1, 0], [2, 0]], strengths: [0, 0.5, 1] }
  const { features } = windShapes([line, line, { ...line, strengths: [0, 0, 0] }])
  expect(features.map(({ properties, geometry }) => [properties.strength, geometry.coordinates.length])).toEqual([[0.5, 2], [1, 2]])
})
