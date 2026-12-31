import type { AppModule } from '@/core'
import { MAP_SLOTS } from '@/modules/map'
import EarthquakeMarks from './components/earthquake_marks'
import EarthquakesPanel from './components/earthquakes_panel'
import EarthquakesSource from './components/earthquakes_source'
import { manifest } from './manifest'

export const EarthquakesModule: AppModule = {
  manifest,
  setup: ({ components }) => {
    components.add({ slot: MAP_SLOTS.layers, component: EarthquakeMarks, priority: 50 })
    components.add({ slot: MAP_SLOTS.panel, component: EarthquakesPanel, priority: 50 })
    components.add({ slot: MAP_SLOTS.source, component: EarthquakesSource, priority: 50 })
  },
}
