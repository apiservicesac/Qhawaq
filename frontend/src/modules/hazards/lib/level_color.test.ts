import { describe, expect, it } from 'vitest'
import { levelColor, levelPaint } from './level_color'

const legend = [
  { label: 'Nivel 1', color: '#ffff05', opacity: 0.7, minimum: 1, below: 2 },
  { label: 'Nivel 2', color: '#fb0505', opacity: 1, minimum: 2, below: 3 },
]

describe('level colors', () => {
  it('gives each level the color of its source', () => {
    expect(levelColor(legend, 1)).toBe('#ffff05b3')
    expect(levelColor(legend, 2)).toBe('#fb0505ff')
  })

  it('leaves transparent what has no level', () => {
    expect(levelColor(legend, 0)).toBe('rgba(0, 0, 0, 0)')
    expect(levelPaint(legend)).toEqual(['step', ['get', 'level'], 'rgba(0, 0, 0, 0)', 1, '#ffff05b3', 2, '#fb0505ff'])
  })
})
