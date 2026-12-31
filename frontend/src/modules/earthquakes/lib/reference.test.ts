import { describe, expect, it } from 'vitest'
import { shortReference } from './reference'

describe('shortReference', () => {
  it('keeps the nearest town and the department', () => {
    expect(shortReference('35 km al SO de Sancos, Huanca Sancos - Ayacucho')).toBe('35 km al SO de Sancos, Ayacucho')
  })

  it('leaves alone what comes in another form', () => {
    expect(shortReference('Peru-Ecuador border region')).toBe('Peru-Ecuador border region')
    expect(shortReference('')).toBe('')
  })
})
