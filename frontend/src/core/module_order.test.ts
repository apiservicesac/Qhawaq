import { describe, expect, it } from 'vitest'
import { moduleOrder } from './module_order'

const named = (name: string, depends: string[] = []) => ({ manifest: { name, depends } })

describe('moduleOrder', () => {
  it('puts each module after the ones it depends on', () => {
    const ordered = moduleOrder([named('place', ['map']), named('map', ['shell']), named('shell')])
    expect(ordered.map(module => module.manifest.name)).toEqual(['shell', 'map', 'place'])
  })

  it('refuses a circle and a module that is not there', () => {
    expect(() => moduleOrder([named('map', ['place']), named('place', ['map'])])).toThrow('Circular')
    expect(() => moduleOrder([named('map', ['shell'])])).toThrow('Missing module "shell"')
  })
})
