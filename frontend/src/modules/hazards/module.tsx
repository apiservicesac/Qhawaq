import type { AppModule } from '@/core'
import { HAZARD_LAYERS, MAP_SLOTS, thumbnailSlot } from '@/modules/map'
import HazardLegend from './components/hazard_legend'
import HazardSource from './components/hazard_source'
import HazardThumbnail from './components/hazard_thumbnail'
import SelectedHazard from './components/selected_hazard'
import { manifest } from './manifest'

export const HazardsModule: AppModule = {
  manifest,
  setup: ({ components }) => {
    components.add({ slot: MAP_SLOTS.layers, component: SelectedHazard, priority: 90 })
    components.add({ slot: MAP_SLOTS.legend, component: HazardLegend, priority: 90 })
    components.add({ slot: MAP_SLOTS.source, component: HazardSource, priority: 90 })
    for (const kind of HAZARD_LAYERS) {
      components.add({ slot: thumbnailSlot(kind), component: () => <HazardThumbnail kind={kind} />, priority: 0 })
    }
  },
}
