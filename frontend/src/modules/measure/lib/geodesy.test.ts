import { expect, test } from 'vitest'
import { areaOf, closed, distanceBetween, lengthOf } from './geodesy'

const LIMA = [-77.0428, -12.0464]
const CUSCO = [-71.9675, -13.5319]

test('measures the flight from Lima to Cusco', () => {
  expect(distanceBetween(LIMA, CUSCO) / 1000).toBeCloseTo(574, -1)
  expect(lengthOf([LIMA, CUSCO, LIMA])).toBeCloseTo(2 * distanceBetween(LIMA, CUSCO))
})

test('measures a square degree at the equator, in any direction', () => {
  const square = [[-75, 0], [-74, 0], [-74, -1], [-75, -1]]
  expect(areaOf(square) / 1e6).toBeCloseTo(12_363, -2)
  expect(areaOf([...square].reverse())).toBeCloseTo(areaOf(square))
  expect(lengthOf(closed(square)) / 1000).toBeCloseTo(444.8, 0)
})
