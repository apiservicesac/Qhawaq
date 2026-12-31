import { useEffect, useRef } from 'react'
import { useDepartmentShapes } from '../api/use_department_shapes'
import { useOutline } from '../api/use_outline'
import { useReliefImage } from '../api/use_relief_image'
import { THUMBNAIL } from '../lib/constants'
import { createProjection, type Projection } from '../lib/projection'
import { drawDepartments, drawOutline, drawRelief } from '../lib/thumbnail'

const { width, height, center, zoom } = THUMBNAIL
const projection = createProjection(width, height, center, zoom)

export type ThumbnailPainter = (context: CanvasRenderingContext2D, projection: Projection) => void

export default function MapThumbnail({ paint }: { paint: ThumbnailPainter | null }) {
  const canvas = useRef<HTMLCanvasElement>(null)
  const relief = useReliefImage().data
  const outline = useOutline().data
  const departments = useDepartmentShapes().data
  useEffect(() => {
    // Thousands of corners in a tiny picture drawn once: the graphics card takes far longer than the processor.
    const context = canvas.current?.getContext('2d', { willReadFrequently: true })
    if (!context || !relief || !outline) return
    context.clearRect(0, 0, width, height)
    drawRelief(context, projection, relief)
    paint?.(context, projection)
    drawDepartments(context, projection, departments ?? [])
    drawOutline(context, projection, outline)
  }, [relief, outline, departments, paint])
  return <canvas ref={canvas} width={width} height={height} aria-hidden className="block size-full object-cover dark:brightness-75" />
}
