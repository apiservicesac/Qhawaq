import { describe, expect, it } from 'vitest'
import { readMapParams, writeLimits, writeOverlays } from './map_params'

const today = '2026-12-30'
const read = (query: string) => readMapParams(new URLSearchParams(query), today)

describe('readMapParams', () => {
  it('opens with the gullies and the earthquakes of today', () => {
    expect(read('')).toEqual({
      layer: 'gully', overlays: ['earthquakes'], start: today, day: today, hour: null, point: null, panel: null,
      ground: 'relief', limits: ['departments', 'provinces', 'districts'], isTilted: false,
    })
  })

  it('opens what a link says', () => {
    expect(read('layer=wind&overlays=clouds&start=2026-12-20&day=2026-12-22&hour=13&latitude=-5.2&longitude=-80.6&ground=satellite&limits=districts&view=3d')).toEqual({
      layer: 'wind', overlays: ['clouds'], start: '2026-12-20', day: '2026-12-22', hour: 13,
      point: { latitude: -5.2, longitude: -80.6 }, panel: null, ground: 'satellite', limits: ['districts'], isTilted: true,
    })
  })

  it('ignores what makes no sense', () => {
    const params = read('layer=snow&start=2030-01-01&day=2026-01-01&hour=5&latitude=200&longitude=1&panel=other')
    expect(params).toMatchObject({ layer: 'gully', start: today, day: today, hour: null, point: null, panel: null })
  })

  it('remembers that there are no overlays', () => {
    expect(read(`overlays=${writeOverlays([])}`).overlays).toEqual([])
  })

  it('remembers which borders are hidden', () => {
    expect(read(`limits=${writeLimits([])}`).limits).toEqual([])
    expect(writeLimits(['departments', 'provinces', 'districts'])).toBeNull()
  })
})
