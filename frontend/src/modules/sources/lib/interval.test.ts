import { expect, it } from 'vitest'
import { readInterval } from './interval'

it('says each interval in its own unit', () => {
  expect(readInterval(120)).toEqual({ unit: 'minutes', count: 2 })
  expect(readInterval(10_800)).toEqual({ unit: 'hours', count: 3 })
  expect(readInterval(2_592_000)).toEqual({ unit: 'days', count: 30 })
  expect(readInterval(31_536_000)).toEqual({ unit: 'years', count: 1 })
})
