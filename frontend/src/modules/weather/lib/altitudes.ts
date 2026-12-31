import { env } from '@/config/env'
import { loadImage } from '@/lib/images'
import { FIELD_TILES } from './constants'
import { FIELD_HEIGHT, FIELD_WIDTH } from './field_canvas'

const { zoom, left, top, columns, rows, pixels } = FIELD_TILES

// The height of each pixel of the field, from the terrain tiles of the map.
export async function loadAltitudes(): Promise<Float32Array> {
  const canvas = new OffscreenCanvas(FIELD_WIDTH, FIELD_HEIGHT)
  const context = canvas.getContext('2d', { willReadFrequently: true })
  if (!context) throw new Error('This browser cannot read images')
  const tiles = Array.from({ length: columns * rows }, (_, index) => [index % columns, Math.floor(index / columns)])
  const drawn = await Promise.all(tiles.map(async ([column, row]) => {
    const image = await loadImage(`${env.TILES_BASE}/relief/${zoom}/${left + column}/${top + row}`).catch(() => null)
    if (image) context.drawImage(image, column * pixels, row * pixels, pixels, pixels)
    return image !== null
  }))
  // At sea level everywhere, the mountains would look warm.
  if (!drawn.includes(true)) throw new Error('The altitudes did not arrive')
  const { data } = context.getImageData(0, 0, FIELD_WIDTH, FIELD_HEIGHT)
  return Float32Array.from({ length: FIELD_WIDTH * FIELD_HEIGHT }, (_, index) => {
    const [red, green, blue, alpha] = data.subarray(index * 4, index * 4 + 4)
    return alpha === 0 ? 0 : red * 256 + green + blue / 256 - 32768
  })
}
