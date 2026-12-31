import { expect, test } from 'vitest'
import { mapScale, metersPerPixel } from './map_scale'

test('a pixel covers less ground far from the equator and closer to it', () => {
  expect(metersPerPixel(0, 0)).toBeCloseTo(78_271.5, 0)
  expect(metersPerPixel(-12, 8)).toBeCloseTo(299.1, 0)
})

test('the scale is a round distance that fits', () => {
  expect(mapScale(300)).toEqual({ meters: 20_000, pixels: 20_000 / 300 })
  expect(mapScale(1).meters).toBe(100)
  expect(mapScale(5).meters).toBe(500)
})
