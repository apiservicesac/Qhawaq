import { componentRegistry, moduleOrder, routerRegistry } from '@/core'
import { DevelopersModule } from '@/modules/developers/module'
import { DownloadsModule } from '@/modules/downloads/module'
import { EarthquakesModule } from '@/modules/earthquakes/module'
import { HazardsModule } from '@/modules/hazards/module'
import { MapModule } from '@/modules/map/module'
import { MeasureModule } from '@/modules/measure/module'
import { PlaceModule } from '@/modules/place/module'
import { SatelliteModule } from '@/modules/satellite/module'
import { SearchModule } from '@/modules/search/module'
import { ShellModule } from '@/modules/shell/module'
import { SourcesModule } from '@/modules/sources/module'
import { WeatherModule } from '@/modules/weather/module'
import { ZoneModule } from '@/modules/zone/module'

export function bootstrap() {
  const modules = moduleOrder([
    ShellModule, SearchModule, MapModule, HazardsModule, WeatherModule, EarthquakesModule, SatelliteModule,
    PlaceModule, DownloadsModule, MeasureModule, ZoneModule, SourcesModule, DevelopersModule,
  ])
  for (const module of modules) {
    routerRegistry.add(module.manifest.routes ?? [])
    module.setup?.({ components: componentRegistry })
  }
}
