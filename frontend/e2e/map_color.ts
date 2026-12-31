import type { Page } from '@playwright/test'

// How strong the color in the middle of the map is, from 0 (gray) to 255: the relief alone is almost gray.
export async function mapColorStrength(page: Page): Promise<number> {
  const box = await page.locator('.maplibregl-canvas').boundingBox()
  if (!box) return 0
  const clip = { x: box.x + box.width / 2, y: box.y + box.height / 2, width: 24, height: 24 }
  const picture = (await page.screenshot({ clip })).toString('base64')
  return page.evaluate(async address => {
    const image = await createImageBitmap(await (await fetch(address)).blob())
    const context = new OffscreenCanvas(image.width, image.height).getContext('2d')
    if (!context) return 0
    context.drawImage(image, 0, 0)
    const { data } = context.getImageData(0, 0, image.width, image.height)
    const strengths = Array.from({ length: data.length / 4 }, (_, index) => {
      const channels = data.subarray(index * 4, index * 4 + 3)
      return Math.max(...channels) - Math.min(...channels)
    })
    return strengths.sort((one, other) => one - other)[Math.floor(strengths.length / 2)]
  }, `data:image/png;base64,${picture}`)
}
