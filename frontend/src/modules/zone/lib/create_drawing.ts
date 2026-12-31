import type { Position } from 'geojson'
import type { Map as MapLibreMap } from 'maplibre-gl'
import { TerraDraw, TerraDrawPolygonMode, TerraDrawSelectMode } from 'terra-draw'
import { TerraDrawMapLibreGLAdapter } from 'terra-draw-maplibre-gl-adapter'
import { MARGIN_PIXELS } from './constants'

type Hex = `#${string}`

const FLAGS = { polygon: { feature: { draggable: true, coordinates: { midpoints: true, draggable: true, deletable: true } } } }

// Draws one zone and, once it is closed, lets people move its corners.
export function createDrawing(map: MapLibreMap, color: Hex, onDraw: (corners: Position[]) => void): () => void {
  const line = { fillColor: color, fillOpacity: 0.18, outlineColor: color, outlineWidth: 3 }
  const drawing = new TerraDraw({
    adapter: new TerraDrawMapLibreGLAdapter({ map }),
    modes: [
      new TerraDrawPolygonMode({ pointerDistance: MARGIN_PIXELS, styles: line }),
      new TerraDrawSelectMode({
        flags: FLAGS, pointerDistance: MARGIN_PIXELS,
        styles: {
          selectedPolygonColor: color, selectedPolygonFillOpacity: 0.18, selectedPolygonOutlineColor: color, selectedPolygonOutlineWidth: 3,
          selectionPointColor: '#FFFFFF', selectionPointWidth: 7, selectionPointOutlineColor: color, selectionPointOutlineWidth: 3,
          midPointColor: color, midPointWidth: 4, midPointOutlineColor: '#FFFFFF', midPointOutlineWidth: 1,
        },
      }),
    ],
  })
  drawing.start()
  drawing.setMode('polygon')
  drawing.on('finish', (identifier, { mode }) => {
    const zone = drawing.getSnapshotFeature(identifier)
    if (zone?.geometry.type !== 'Polygon') return
    onDraw(zone.geometry.coordinates[0].slice(0, -1))
    if (mode === 'polygon') {
      drawing.setMode('select')
      drawing.selectFeature(identifier)
    }
  })
  return () => drawing.stop()
}
