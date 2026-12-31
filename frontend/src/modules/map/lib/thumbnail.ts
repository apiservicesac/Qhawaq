import type { Polygon } from 'geojson'
import { RELIEF_BOX } from './constants'
import type { CountryShape } from './country_tile'
import { projectLatitude, projectLongitude, type Projection } from './projection'

export function drawRelief(context: CanvasRenderingContext2D, { toPixel }: Projection, relief: HTMLImageElement) {
  const [left, top] = toPixel(projectLongitude(RELIEF_BOX.west), projectLatitude(RELIEF_BOX.north))
  const [right, bottom] = toPixel(projectLongitude(RELIEF_BOX.east), projectLatitude(RELIEF_BOX.south))
  context.drawImage(relief, left, top, right - left, bottom - top)
}

export function tracePolygon(context: CanvasRenderingContext2D, { toPixel }: Projection, { coordinates }: Polygon) {
  context.beginPath()
  for (const ring of coordinates) {
    for (const [longitude, latitude] of ring) context.lineTo(...toPixel(projectLongitude(longitude), projectLatitude(latitude)))
    context.closePath()
  }
}

export function traceRings(context: CanvasRenderingContext2D, { toPixel }: Projection, rings: CountryShape['rings']) {
  context.beginPath()
  for (const ring of rings) {
    for (const [worldX, worldY] of ring) context.lineTo(...toPixel(worldX, worldY))
    context.closePath()
  }
}

export function drawDepartments(context: CanvasRenderingContext2D, projection: Projection, departments: CountryShape[]) {
  context.strokeStyle = 'rgba(18, 33, 38, 0.5)'
  context.lineWidth = 0.8
  for (const { rings } of departments) {
    traceRings(context, projection, rings)
    context.stroke()
  }
}

export function drawOutline(context: CanvasRenderingContext2D, projection: Projection, outline: Polygon) {
  tracePolygon(context, projection, outline)
  context.strokeStyle = '#101820'
  context.lineWidth = 1.4
  context.stroke()
}
