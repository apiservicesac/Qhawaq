import type { AppModule } from '@/core'
import { MAP_SLOTS } from '@/modules/map'
import ZoneControl from './components/zone_control'
import ZoneLayer from './components/zone_layer'
import ZonePanel from './components/zone_panel'
import { manifest } from './manifest'

export const ZoneModule: AppModule = {
  manifest,
  setup: ({ components }) => {
    components.add({ slot: MAP_SLOTS.controls, component: ZoneControl, priority: 0 })
    components.add({ slot: MAP_SLOTS.layers, component: ZoneLayer, priority: 10 })
    components.add({ slot: MAP_SLOTS.panel, component: ZonePanel, priority: 0 })
  },
}
