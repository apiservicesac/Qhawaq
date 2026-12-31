import type { AppModule } from '@/core'
import { MAP_SLOTS } from '@/modules/map'
import Clouds from './components/clouds'
import NaturalEvents from './components/natural_events'
import SatelliteSource from './components/satellite_source'
import { manifest } from './manifest'

export const SatelliteModule: AppModule = {
  manifest,
  setup: ({ components }) => {
    components.add({ slot: MAP_SLOTS.layers, component: Clouds, priority: 100 })
    components.add({ slot: MAP_SLOTS.layers, component: NaturalEvents, priority: 40 })
    components.add({ slot: MAP_SLOTS.source, component: SatelliteSource, priority: 40 })
  },
}
