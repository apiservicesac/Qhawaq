import type { AppModule } from '@/core'
import { MAP_SLOTS } from '@/modules/map'
import ChosenPoint from './components/chosen_point'
import PlaceCard from './components/place_card'
import { manifest } from './manifest'

export const PlaceModule: AppModule = {
  manifest,
  setup: ({ components }) => {
    components.add({ slot: MAP_SLOTS.layers, component: ChosenPoint, priority: 0 })
    components.add({ slot: MAP_SLOTS.panel, component: PlaceCard, priority: 90 })
  },
}
