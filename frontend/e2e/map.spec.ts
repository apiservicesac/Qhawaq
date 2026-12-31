import { mapColorStrength } from './map_color'
import { expect, test } from './recorded_api'

test('changes the layer, the day and the overlays, and keeps them in the address', async ({ page }) => {
  await page.goto('/')
  await expect(page.getByRole('region', { name: 'Quebradas, nivel de hoy' })).toBeVisible()

  await page.getByRole('radio', { name: 'Crecidas de ríos' }).click()
  await expect(page.getByRole('region', { name: 'Crecidas de ríos, nivel de hoy' })).toBeVisible()
  const day = page.getByRole('slider', { name: 'Día' })
  await day.press('ArrowRight')
  await expect(day).toHaveAttribute('aria-valuetext', 'jueves 31 dic')
  await expect(page.getByRole('region', { name: 'Crecidas de ríos, 31 dic' })).toBeVisible()
  await page.getByRole('switch', { name: 'Sismos' }).click()

  await expect(page).toHaveURL(/layer=river_flood.*day=2026-12-31.*overlays=none/)
  await page.reload()
  await expect(page.getByRole('region', { name: 'Crecidas de ríos, 31 dic' })).toBeVisible()
  await expect(page.getByRole('switch', { name: 'Sismos' })).not.toBeChecked()
})

test('moves through the hours of the forecast', async ({ page }) => {
  await page.goto('/?layer=temperature')
  const day = page.getByRole('slider', { name: 'Día' })
  await expect(day).toHaveAttribute('aria-valuetext', 'Hoy, miércoles 30 dic, 19:00')
  await day.press('ArrowRight')
  await day.press('ArrowRight')
  await expect(day).toHaveAttribute('aria-valuetext', 'jueves 31 dic, 01:00')
  await expect(page.getByText('NOAA GFS, corrida del 30 dic, 13:00')).toBeVisible()
})

test('goes to a past day with the calendar and comes back', async ({ page }) => {
  await page.goto('/')
  await page.getByRole('button', { name: 'Elegir el primer día' }).click()
  const calendar = page.getByRole('dialog', { name: 'Elegir el primer día' })
  await expect(calendar.getByText('Diciembre 2026')).toBeVisible()
  await calendar.getByRole('button', { name: 'martes 29 dic 2026' }).click()
  await expect(page.getByText('Peligros del 29 dic')).toBeVisible()
  await expect(page.getByRole('radio', { name: 'Lluvia en 7 días' })).toHaveCount(0)

  await page.getByRole('button', { name: 'Elegir el primer día' }).click()
  await page.getByRole('button', { name: 'Volver a hoy, mié 30 dic' }).click()
  await expect(page.getByText('Peligros de hoy')).toBeVisible()
})

test('filters the earthquakes', async ({ page }) => {
  await page.goto('/')
  await page.getByRole('button', { name: 'Sismos' }).click()
  const panel = page.getByRole('complementary', { name: 'Sismos' })
  await expect(panel.getByText(/^\d+ sismos$/)).toBeVisible()
  const asked = page.waitForRequest(request => request.url().includes('minimum_magnitude=4.5') && request.url().includes('start=2025-12-31'))
  await panel.getByText('1 año').click()
  await panel.getByRole('slider', { name: 'Magnitud mínima' }).press('ArrowRight')
  await asked
  await panel.getByRole('button', { name: 'Cerrar los sismos' }).click()
  await expect(panel).toHaveCount(0)
})

test('draws a zone and downloads its data', async ({ page }) => {
  await page.goto('/?panel=zone')
  const map = page.getByRole('region', { name: 'Mapa', exact: true }).first()
  const box = await map.boundingBox()
  if (!box) throw new Error('The map is not there')
  const download = page.getByRole('button', { name: 'Descargar 3 archivos' })
  await expect(page.locator('.maplibregl-canvas')).toBeVisible()
  await page.waitForTimeout(3_000)
  for (const [across, down] of [[0.3, 0.45], [0.6, 0.45], [0.6, 0.7], [0.3, 0.7], [0.3, 0.45]]) {
    await page.mouse.move(box.x + box.width * across, box.y + box.height * down)
    await page.mouse.down()
    await page.mouse.up()
    await page.waitForTimeout(400)
  }
  await expect(page.getByText('4 esquinas. Puede moverlas.')).toBeVisible()
  const asked = page.waitForRequest(request => request.url().includes('/downloads/gullies') && request.url().includes('polygon='))
  const file = page.waitForEvent('download')
  await download.click()
  await asked
  expect((await file).suggestedFilename()).toBe('qhawaq_gullies_2026-12-29_2026-12-30.geojson')
  await page.getByRole('button', { name: 'Quitar la zona' }).click()
  await expect(page.getByRole('button', { name: 'Dibuje una zona en el mapa' })).toBeDisabled()
})

test('colors the country with the temperature', async ({ page }) => {
  await page.goto('/?layer=temperature&overlays=none')
  await expect.poll(() => mapColorStrength(page)).toBeGreaterThan(50)
})

test('keeps every change when they come one right after the other', async ({ page }) => {
  await page.goto('/')
  await expect(page.getByRole('switch', { name: 'Sismos' })).toBeVisible()
  await page.evaluate(async () => {
    const controls = document.querySelectorAll<HTMLElement>('input[value="river_flood"], [role=switch]')
    for (const control of [...controls].slice(0, 3)) {
      control.click()
      await new Promise(resolve => setTimeout(resolve))
    }
  })
  await expect(page).toHaveURL(/layer=river_flood&overlays=clouds$/)
})
