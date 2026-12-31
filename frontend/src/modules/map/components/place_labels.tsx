import { useQueries } from '@tanstack/react-query'
import { Layer, Source } from '@vis.gl/react-maplibre'
import { placesOfLevelQuery } from '@/modules/search'
import type { Theme } from '@/stores/theme_store'
import { MAP_COLORS, ZOOM } from '../lib/constants'
import { labelPoints } from '../lib/label_points'

export default function PlaceLabels({ theme }: { theme: Theme }) {
  const [departments, provinces] = useQueries({ queries: [placesOfLevelQuery('department'), placesOfLevelQuery('province')] })
  const paint = { 'text-color': MAP_COLORS[theme].text, 'text-halo-color': MAP_COLORS[theme].halo, 'text-halo-width': 1.4 }
  return (
    <>
      <Source id="department_names" type="geojson" data={labelPoints(departments.data ?? [])}>
        <Layer id="department_names" type="symbol" minzoom={4.9} maxzoom={ZOOM.last_department_names} paint={paint}
          layout={{ 'text-field': ['get', 'name'], 'text-font': ['Inter'], 'text-size': 13, 'text-padding': 6 }} />
      </Source>
      <Source id="province_names" type="geojson" data={labelPoints(provinces.data ?? [])}>
        <Layer id="province_names" type="symbol" minzoom={ZOOM.province_names} paint={paint}
          layout={{ 'text-field': ['get', 'name'], 'text-font': ['Inter'], 'text-size': 13, 'text-padding': 6 }} />
      </Source>
    </>
  )
}
