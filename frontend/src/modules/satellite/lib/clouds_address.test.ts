import { expect, it } from 'vitest'
import { cloudsAddress } from './clouds_address'

it('asks for the last image today and for an afternoon in the past', () => {
  expect(cloudsAddress('2026-12-30', '2026-12-30')).toContain('/default/default/')
  expect(cloudsAddress('2027-01-02', '2026-12-30')).toContain('/default/default/')
  expect(cloudsAddress('2026-12-28', '2026-12-30')).toContain('/default/2026-12-28T18:00:00Z/')
})
