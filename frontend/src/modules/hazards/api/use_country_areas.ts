import { useQuery } from '@tanstack/react-query'
import { readCountryTile } from '@/modules/map'
import { HAZARD_TILES_LAYER } from '../lib/constants'
import { hazardQuery } from '../lib/hazard_tiles'
import type { HazardArea, HazardKind } from '../types/hazards.types'

export function useCountryAreas(kind: HazardKind, day: string, enabled: boolean) {
  return useQuery({
    queryKey: ['country_areas', kind, day],
    enabled,
    queryFn:  async (): Promise<HazardArea[]> => {
      const shapes = await readCountryTile('hazards', HAZARD_TILES_LAYER, hazardQuery(kind, day))
      return shapes.map(({ properties, rings }) => ({ level: Number(properties.level), rings }))
    },
  })
}
