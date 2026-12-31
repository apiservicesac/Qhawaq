import { describe, expect, it } from 'vitest'
import { rampColor, rampGradient } from './ramp'

describe('rampColor', () => {
  it('goes from one stop to the next', () => {
    expect(rampColor('temperature', 0)).toEqual([74, 134, 200, 175])
    expect(rampColor('temperature', 4)).toEqual([86, 160, 198, 175])
  })

  it('stays at the ends', () => {
    expect(rampColor('temperature', -30)).toEqual([96, 78, 168, 175])
    expect(rampColor('temperature', 60)).toEqual([196, 52, 52, 175])
  })

  it('does not draw a drizzle and lets the rain show little by little', () => {
    expect(rampColor('precipitation', 0.1)[3]).toBe(0)
    expect(rampColor('precipitation', 1)[3]).toBe(82)
    expect(rampColor('precipitation', 30)[3]).toBe(215)
  })

  it('draws the same colors in the legend', () => {
    expect(rampGradient('rain_week')).toContain('rgb(176, 219, 214) 10%')
  })
})
