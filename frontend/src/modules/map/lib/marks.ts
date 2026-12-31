import type { MapLayerMouseEvent } from '@vis.gl/react-maplibre'

// What a layer carries when its marks answer to a click by themselves.
export const MARK = { isMark: true }

export function touchesMark({ target, point }: MapLayerMouseEvent): boolean {
  return target.queryRenderedFeatures(point).some(({ layer }) => (layer.metadata as typeof MARK | undefined)?.isMark)
}
