import { expect, it } from 'vitest'
import { polygonText } from './polygon_text'

it('writes a polygon as the API takes it', () => {
  expect(polygonText([[-80.1234567, -5], [-79, -5.5]])).toBe('-80.12346,-5.00000;-79.00000,-5.50000')
})
