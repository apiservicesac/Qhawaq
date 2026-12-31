import type * as React from 'react'
import { useState } from 'react'
import { Map, type MapProps } from '@vis.gl/react-maplibre'
import { setWorkerUrl } from 'maplibre-gl'
import workerAddress from 'maplibre-gl/dist/maplibre-gl-worker.mjs?url'
import { useTranslation } from 'react-i18next'
import { useThemeStore } from '@/stores/theme_store'
import { COUNTRY_BOX, MAP_LIMITS, ZOOM } from '../lib/constants'
import { createMapStyle } from '../lib/map_style'
import type { MapPoint } from '../types/map.types'
import PlaceLabels from './place_labels'

setWorkerUrl(workerAddress)

const { west, south, east, north } = COUNTRY_BOX

interface MapCanvasProps extends MapProps {
  center?: MapPoint | null
}

export default function MapCanvas({ center, children, ...props }: React.PropsWithChildren<MapCanvasProps>) {
  const { t } = useTranslation('map')
  const theme = useThemeStore(state => state.theme)
  const [initialView] = useState(() => center
    ? { ...center, zoom: ZOOM.point }
    : { bounds: [west, south, east, north] as [number, number, number, number], fitBoundsOptions: { padding: 24 } })
  return (
    <Map mapStyle={createMapStyle(theme)} initialViewState={initialView} minZoom={ZOOM.least} maxZoom={ZOOM.most} maxBounds={MAP_LIMITS}
      attributionControl={false} dragRotate={false} touchPitch={false} pitchWithRotate={false} style={{ position: 'absolute', inset: 0 }}
      locale={{ 'Map.Title': t('map') }} {...props}>
      <PlaceLabels theme={theme} />
      {children}
    </Map>
  )
}
