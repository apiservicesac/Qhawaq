import { describe, expect, it } from 'vitest'
import { createFormat } from './format'

describe('createFormat', () => {
  it('writes dates as people do in Peru', () => {
    const format = createFormat('es')
    expect(format.weekday('2026-12-30')).toBe('mié')
    expect(format.dayShort('2026-12-30')).toBe('30 dic')
    expect(format.dayLong('2026-12-30')).toBe('miércoles 30 dic')
    expect(format.dayWithYear('2026-12-30')).toBe('miércoles 30 dic 2026')
    expect(format.dayTitle('2026-12-30')).toBe('Miércoles 30 de diciembre')
    expect(format.month('2026-12-30')).toBe('Diciembre 2026')
    expect(format.hour('2026-12-30T23:53:00Z')).toBe('18:53')
    expect(format.number(1234.56, 1)).toBe('1,234.6')
  })

  it('writes them in English too', () => {
    const format = createFormat('en')
    expect(format.dayLong('2026-12-30')).toBe('Wednesday, Dec 30')
    expect(format.dayTitle('2026-12-30')).toBe('Wednesday, December 30')
  })
})
