import type * as React from 'react'
import { ActivityIcon, CloudIcon, DatabaseIcon, FlameIcon, MapPinIcon, MountainIcon, StarIcon, ThermometerIcon, TriangleAlertIcon, WavesIcon, WindIcon } from 'lucide-react'
import GullyIcon from '@/components/gully_icon'
import type { Api } from '@/lib/api.schemas'
import type { Tone } from '@/lib/tone'

export const SOURCE_ICONS: Record<string, React.ElementType> = {
  ign_boundaries: MapPinIcon, terrain_cells: MountainIcon, senamhi_weather_warnings: TriangleAlertIcon, senamhi_gullies: GullyIcon,
  senamhi_wildfires: FlameIcon, senamhi_river_floods: WavesIcon, igp_earthquakes: ActivityIcon, usgs_earthquakes: ActivityIcon,
  noaa_gfs: ThermometerIcon, noaa_metar: WindIcon, senamhi_stations: CloudIcon, nasa_eonet: StarIcon,
}
export const UNKNOWN_SOURCE_ICON = DatabaseIcon

export const STATE_TONES: Record<Api<'SourceState'>, Tone> = { current: 'success', late: 'warning', failing: 'danger', waiting: 'neutral' }

export const INTERVAL_UNITS = [
  { name: 'years', seconds: 31_536_000 }, { name: 'days', seconds: 86_400 },
  { name: 'hours', seconds: 3_600 }, { name: 'minutes', seconds: 60 },
] as const
