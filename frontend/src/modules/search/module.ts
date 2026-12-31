import type { AppModule } from '@/core'
import { SHELL_SEARCH_SLOT } from '@/modules/shell'
import MapSearch from './components/map_search'
import { manifest } from './manifest'

export const SearchModule: AppModule = {
  manifest,
  setup: ({ components }) => {
    components.add({ slot: SHELL_SEARCH_SLOT, component: MapSearch, priority: 0 })
  },
}
