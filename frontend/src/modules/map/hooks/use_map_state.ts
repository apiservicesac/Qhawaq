import { useQueryParams } from '@/hooks/use_query_params'
import { today } from '@/lib/days'
import { TILTED_VIEW } from '../lib/constants'
import { readMapParams, writeLimits, writeOverlays } from '../lib/map_params'
import type { BaseLayer, Ground, Limit, MapPoint, Overlay, Panel, TimelineStep } from '../types/map.types'

export function useMapState() {
  const [params, update] = useQueryParams()
  const now = today()
  const state = readMapParams(params, now)
  return {
    ...state,
    isPast:    state.start < now,
    showLayer: (layer: BaseLayer) => update({ layer, hour: null }),
    showOverlay: (overlay: Overlay, shown: boolean) => update(current => {
      const { overlays, panel } = readMapParams(current, now)
      const others = overlays.filter(other => other !== overlay)
      return {
        overlays: writeOverlays(shown ? [...others, overlay] : others),
        ...(!shown && panel === overlay ? { panel: null } : {}),
      }
    }),
    startOn: (day: string) => update({
      start: day === now ? null : day, day: null, hour: null,
      ...(day < now && state.layer === 'rain_week' ? { layer: 'precipitation' } : {}),
    }),
    goTo: ({ day, hour }: TimelineStep) => update({ day: day === state.start ? null : day, hour }),
    choosePoint: (point: MapPoint) => update({
      latitude: point.latitude.toFixed(4), longitude: point.longitude.toFixed(4), panel: null,
    }),
    leavePoint: () => update({ latitude: null, longitude: null }),
    openPanel: (panel: Panel) => update({
      panel, latitude: null, longitude: null,
      ...(panel === 'earthquakes' && !state.overlays.includes(panel) ? { overlays: writeOverlays([...state.overlays, panel]) } : {}),
    }),
    closePanel: () => update({ panel: null }),
    showGround: (ground: Ground) => update({ ground: ground === 'relief' ? null : ground }),
    showLimit: (limit: Limit, shown: boolean) => update(current => {
      const others = readMapParams(current, now).limits.filter(other => other !== limit)
      return { limits: writeLimits(shown ? [...others, limit] : others) }
    }),
    tilt: (isTilted: boolean) => update({ view: isTilted ? TILTED_VIEW : null }),
  }
}
