import { expect, test } from 'vitest'
import { hexagonShapes } from './hexagon_shapes'

test('draws each cell closed, with its color', () => {
  const [hexagon] = hexagonShapes([{ cell: '868e62c37ffffff', value: 20 }], 'temperature').features
  const [ring] = hexagon.geometry.coordinates
  expect(ring).toHaveLength(7)
  expect(ring[0]).toEqual(ring[6])
  expect(hexagon.properties.color).toMatch(/^rgba\(\d+, \d+, \d+, [\d.]+\)$/)
})
