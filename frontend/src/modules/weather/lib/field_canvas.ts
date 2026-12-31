import type { Polygon } from 'geojson'
import { latitudeAt, projectLatitude, projectLongitude, tracePolygon, type Projection } from '@/modules/map'
import type { Painted } from '../types/weather.types'
import { FIELD_TILES } from './constants'
import type { PointReader } from './field_values'
import { rampColor } from './ramp'

const { zoom, left, top, columns, rows, pixels } = FIELD_TILES
const TILES_ACROSS = 2 ** zoom
export const FIELD_WIDTH = columns * pixels
export const FIELD_HEIGHT = rows * pixels

const longitudeAt = (pixel: number) => ((left + pixel / pixels) / TILES_ACROSS) * 360 - 180
const latitudeAtPixel = (pixel: number) => latitudeAt((top + pixel / pixels) / TILES_ACROSS)

const PROJECTION: Projection = {
  scale:   TILES_ACROSS * pixels,
  toPixel: (worldX, worldY) => [(worldX * TILES_ACROSS - left) * pixels, (worldY * TILES_ACROSS - top) * pixels],
}

type Corner = [longitude: number, latitude: number]
export const FIELD_CORNERS: [Corner, Corner, Corner, Corner] = [
  [longitudeAt(0), latitudeAtPixel(0)], [longitudeAt(FIELD_WIDTH), latitudeAtPixel(0)],
  [longitudeAt(FIELD_WIDTH), latitudeAtPixel(FIELD_HEIGHT)], [longitudeAt(0), latitudeAtPixel(FIELD_HEIGHT)],
]

export function createFieldCanvas(): HTMLCanvasElement {
  const canvas = document.createElement('canvas')
  canvas.width = FIELD_WIDTH
  canvas.height = FIELD_HEIGHT
  return canvas
}

// Only inside the country: the rest of the box is left out before reading each point.
function countryColumns(outline: Polygon): (row: number) => [number, number] {
  const corners = outline.coordinates[0].map(([longitude, latitude]) =>
    PROJECTION.toPixel(projectLongitude(longitude), projectLatitude(latitude)))
  const first = new Float32Array(FIELD_HEIGHT).fill(FIELD_WIDTH)
  const last = new Float32Array(FIELD_HEIGHT).fill(-1)
  corners.forEach(([startX, startY], index) => {
    const [endX, endY] = corners[(index + 1) % corners.length]
    const [upper, lower] = [Math.max(0, Math.floor(Math.min(startY, endY))), Math.min(FIELD_HEIGHT - 1, Math.ceil(Math.max(startY, endY)))]
    for (let row = upper; row <= lower; row += 1) {
      first[row] = Math.min(first[row], startX, endX)
      last[row] = Math.max(last[row], startX, endX)
    }
  })
  return row => [Math.max(0, Math.floor(first[row])), Math.min(FIELD_WIDTH - 1, Math.ceil(last[row]))]
}

export function paintField(canvas: HTMLCanvasElement, { outline, altitudes, painted, read }: {
  outline: Polygon; altitudes: Float32Array | null; painted: Painted; read: PointReader
}) {
  const context = canvas.getContext('2d')
  if (!context) return
  const image = context.createImageData(FIELD_WIDTH, FIELD_HEIGHT)
  const columnsOf = countryColumns(outline)
  for (let row = 0; row < FIELD_HEIGHT; row += 1) {
    const latitude = latitudeAtPixel(row + 0.5)
    const [start, end] = columnsOf(row)
    for (let column = start; column <= end; column += 1) {
      const index = row * FIELD_WIDTH + column
      const value = read(latitude, longitudeAt(column + 0.5), altitudes?.[index] ?? 0)
      if (value !== null) image.data.set(rampColor(painted, value), index * 4)
    }
  }
  context.globalCompositeOperation = 'source-over'
  context.putImageData(image, 0, 0)
  context.globalCompositeOperation = 'destination-in'
  tracePolygon(context, PROJECTION, outline)
  context.fill()
}
