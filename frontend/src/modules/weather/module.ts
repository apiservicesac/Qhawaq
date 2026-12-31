import type { AppModule } from '@/core'
import { MAP_SLOTS, thumbnailSlot } from '@/modules/map'
import RainThumbnail from './components/rain_thumbnail'
import TemperatureThumbnail from './components/temperature_thumbnail'
import WeatherLayers from './components/weather_layers'
import WeatherLegend from './components/weather_legend'
import WeatherSource from './components/weather_source'
import WeekThumbnail from './components/week_thumbnail'
import WindThumbnail from './components/wind_thumbnail'
import { manifest } from './manifest'

export const WeatherModule: AppModule = {
  manifest,
  setup: ({ components }) => {
    components.add({ slot: MAP_SLOTS.layers, component: WeatherLayers, priority: 80 })
    components.add({ slot: MAP_SLOTS.legend, component: WeatherLegend, priority: 80 })
    components.add({ slot: MAP_SLOTS.source, component: WeatherSource, priority: 80 })
    components.add({ slot: thumbnailSlot('temperature'), component: TemperatureThumbnail, priority: 0 })
    components.add({ slot: thumbnailSlot('precipitation'), component: RainThumbnail, priority: 0 })
    components.add({ slot: thumbnailSlot('wind'), component: WindThumbnail, priority: 0 })
    components.add({ slot: thumbnailSlot('rain_week'), component: WeekThumbnail, priority: 0 })
  },
}
