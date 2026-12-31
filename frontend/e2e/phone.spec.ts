import { expect, test } from './recorded_api'

for (const address of ['/', '/?latitude=-5.19&longitude=-80.63', '/place?latitude=-5.19&longitude=-80.63', '/downloads', '/sources', '/developers']) {
  test(`fits the screen at ${address}`, async ({ page }) => {
    await page.goto(address)
    await expect(page.getByRole('main')).toBeVisible()
    await page.waitForLoadState('networkidle')
    const spare = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth)
    expect(spare).toBe(0)
  })
}

test('chooses a layer in the sheet', async ({ page }) => {
  await page.goto('/')
  await page.getByRole('button', { name: 'Capas' }).tap()
  await page.getByRole('radio', { name: 'Incendios' }).tap()
  await page.getByRole('button', { name: 'Cerrar las capas' }).tap()
  await expect(page.getByRole('region', { name: 'Incendios, nivel de hoy' })).toBeVisible()
})

test('searches a place and walks through the menu', async ({ page }) => {
  await page.goto('/')
  await page.getByRole('button', { name: 'Buscar' }).tap()
  await page.getByRole('combobox').fill('piura')
  await page.getByRole('option').last().tap()
  await expect(page.getByRole('complementary', { name: 'Ficha del lugar' })).toBeVisible()

  await page.getByRole('button', { name: 'Menú' }).tap()
  await expect(page.getByText('Defensa Civil 115')).toBeVisible()
  await page.getByRole('link', { name: 'Descargas' }).tap()
  await expect(page.getByRole('heading', { name: 'Descargas' })).toBeVisible()
})

test('keeps the tools behind one button', async ({ page }) => {
  await page.goto('/')
  await expect(page.getByRole('button', { name: 'Medir' })).toBeHidden()
  await page.getByRole('button', { name: 'Herramientas' }).tap()
  await page.getByRole('button', { name: 'Medir' }).tap()
  await expect(page.getByRole('region', { name: 'Medir' })).toBeVisible()
  await expect(page.getByRole('button', { name: 'Vista 3D' })).toBeHidden()
})
