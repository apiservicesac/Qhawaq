import type * as React from 'react'
import { ActivityIcon, FileIcon, HexagonIcon, ThermometerIcon } from 'lucide-react'
import { HAZARD_ICONS } from '@/modules/hazards'
import type { FileFormat } from '../types/downloads.types'

export const FORMATS: { value: FileFormat; label: string }[] = [
  { value: 'csv', label: 'CSV' }, { value: 'geojson', label: 'GeoJSON' }, { value: 'geoparquet', label: 'GeoParquet' },
]
export const FILE_ENDINGS: Record<FileFormat, string> = { csv: 'csv', geojson: 'geojson', geoparquet: 'parquet' }

export const DATASET_ICONS: Record<string, React.ElementType> = {
  cells: HexagonIcon, earthquakes: ActivityIcon, airport_observations: ThermometerIcon, gullies: HAZARD_ICONS.gully,
  river_floods: HAZARD_ICONS.river_flood, wildfires: HAZARD_ICONS.wildfire, weather_warnings: HAZARD_ICONS.weather,
}
export const UNKNOWN_DATASET_ICON = FileIcon
