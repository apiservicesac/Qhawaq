import type * as React from 'react'
import { useState } from 'react'
import { Map, type MapProps } from '@vis.gl/react-maplibre'
import { setWorkerUrl } from 'maplibre-gl'
import workerAddress from 'maplibre-gl/dist/maplibre-gl-worker.mjs?url'
import { useTranslation } from 'react-i18next'
import { useThemeStore } from '@/stores/theme_store'
import { CLOSEST_ZOOM, COUNTRY_BOX, COUNTRY_PADDING, MAP_LIMITS, STEEPEST_PITCH, TERRAIN, TILT, ZOOM } from '../lib/constants'
import { createMapStyle } from '../lib/map_style'
import type { Ground, MapPoint } from '../types/map.types'
import PlaceLabels from './place_labels'
import SatelliteGround from './satellite_ground'
import StreetsGround from './streets_ground'

setWorkerUrl(workerAddress)

const { west, south, east, north } = COUNTRY_BOX

interface MapCanvasProps extends MapProps {
  center?:   MapPoint | null
  ground?:   Ground
  isTilted?: boolean
}

export default function MapCanvas({ center, ground = 'relief', isTilted = false, children, ...props }: React.PropsWithChildren<MapCanvasProps>) {
  const { t } = useTranslation('map')
  const chosenTheme = useThemeStore(state => state.theme)
  // Over the satellite, borders and names read only in light colors.
  const theme = ground === 'satellite' ? 'dark' : chosenTheme
  const [initialView] = useState(() => ({
    ...(center
      ? { ...center, zoom: ZOOM.point }
      : { bounds: [west, south, east, north] as [number, number, number, number], fitBoundsOptions: { padding: COUNTRY_PADDING } }),
    ...(isTilted ? { pitch: TILT.pitch, bearing: TILT.bearing } : {}),
  }))
  return (
    <Map mapStyle={createMapStyle(theme)} initialViewState={initialView} minZoom={ZOOM.least} maxZoom={CLOSEST_ZOOM[ground]} maxBounds={MAP_LIMITS}
      maxPitch={STEEPEST_PITCH} terrain={isTilted ? TERRAIN : undefined} attributionControl={false} style={{ position: 'absolute', inset: 0 }}
      locale={{ 'Map.Title': t('map') }} {...props}>
      {ground === 'satellite' && <SatelliteGround />}
      {ground === 'streets' && <StreetsGround theme={theme} />}
      <PlaceLabels theme={theme} />
      {children}
    </Map>
  )
}
