import { describe, expect, it } from 'vitest'
import { readCoordinates } from './coordinates'

describe('readCoordinates', () => {
  it('reads latitude and longitude', () => {
    expect(readCoordinates('-5.19, -80.63')).toMatchObject({ latitude: -5.19, longitude: -80.63 })
    expect(readCoordinates('-12 -77')).toMatchObject({ latitude: -12, longitude: -77 })
  })

  it('leaves names and impossible points alone', () => {
    expect(readCoordinates('Piura')).toBeNull()
    expect(readCoordinates('-95, 10')).toBeNull()
    expect(readCoordinates('12')).toBeNull()
  })
})
