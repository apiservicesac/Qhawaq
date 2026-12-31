import type { AppModule } from '@/core'
import { MAP_SLOTS } from '@/modules/map'
import MeasureCard from './components/measure_card'
import MeasureControl from './components/measure_control'
import MeasureLayer from './components/measure_layer'
import { manifest } from './manifest'

export const MeasureModule: AppModule = {
  manifest,
  setup: ({ components }) => {
    components.add({ slot: MAP_SLOTS.controls, component: MeasureControl, priority: 10 })
    components.add({ slot: MAP_SLOTS.layers, component: MeasureLayer, priority: 0 })
    components.add({ slot: MAP_SLOTS.card, component: MeasureCard, priority: 0 })
  },
}
